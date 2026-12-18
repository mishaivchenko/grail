"""Bounded, robots-aware HTTP client for retrieving OLX listing pages.

Access posture (spike 0001): this uses only paths that ``robots.txt`` permits —
category browse pages and listing detail pages. It deliberately refuses ``*/search/``
and ``q=`` keyword-search URLs, which ``robots.txt`` disallows. Retrieval runs
single-flight with a minimum inter-request delay (politeness / rate-limit) and treats
every response body as untrusted data.

NOTE: OLX's Terms of Service restrict automated aggregation; this adapter operates on
the robots-permitted public-access path with that risk accepted explicitly (see
``docs/spikes/0001-olx-retrieval-feasibility.md``). It is bounded and low-volume by
design.
"""

from __future__ import annotations

import time
from datetime import UTC, datetime
from types import TracebackType
from urllib.parse import urlparse

import httpx

from .models import Availability, Condition, ListingObservation
from .parser import parse_listing

_DEFAULT_UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
# Paths disallowed by https://www.olx.ua/robots.txt that this client must never request.
_DISALLOWED_SUBSTRINGS = ("/search/", "/searchform/", "?q=", "&q=", "/api/")


class DisallowedUrlError(ValueError):
    """Raised when a URL targets a robots-disallowed path (e.g. keyword search)."""


class ListingRemovedError(LookupError):
    """Raised when a listing is gone (HTTP 404) — an observable 'removed' signal."""


def _assert_allowed(url: str) -> None:
    host = urlparse(url).netloc.lower()
    if not host.endswith("olx.ua"):
        raise DisallowedUrlError(f"not an olx.ua url: {url!r}")
    lowered = url.lower()
    if any(token in lowered for token in _DISALLOWED_SUBSTRINGS):
        raise DisallowedUrlError(f"robots-disallowed path: {url!r}")


class OlxClient:
    """Minimal retrieval client. One listing at a time, politely rate-limited."""

    def __init__(
        self,
        *,
        min_interval_seconds: float = 2.0,
        timeout_seconds: float = 30.0,
        user_agent: str = _DEFAULT_UA,
        client: httpx.Client | None = None,
    ) -> None:
        self._min_interval = min_interval_seconds
        self._last_request_at = 0.0
        self._client = client or httpx.Client(
            timeout=timeout_seconds,
            follow_redirects=True,
            headers={"User-Agent": user_agent, "Accept-Language": "uk-UA,uk;q=0.9"},
        )

    def __enter__(self) -> OlxClient:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.close()

    def close(self) -> None:
        self._client.close()

    def _throttle(self) -> None:
        elapsed = time.monotonic() - self._last_request_at
        if elapsed < self._min_interval:
            time.sleep(self._min_interval - elapsed)
        self._last_request_at = time.monotonic()

    def fetch_html(self, url: str) -> str:
        """Fetch a permitted page, returning its HTML. Raises on removal / blocking."""
        _assert_allowed(url)
        self._throttle()
        response = self._client.get(url)
        if response.status_code == 404:
            raise ListingRemovedError(url)
        response.raise_for_status()
        return response.text

    def get_observation(self, url: str) -> ListingObservation:
        """Retrieve one listing and normalize it into an observation.

        A ``ListingRemovedError`` is translated here into an explicit REMOVED
        observation so callers can record availability history uniformly.
        """
        observed_at = datetime.now(UTC)
        try:
            html = self.fetch_html(url)
        except ListingRemovedError:
            return ListingObservation(
                source="olx",
                external_id=_external_id_from_url(url),
                canonical_url=url,
                title="",
                price=None,
                currency=None,
                availability=Availability.REMOVED,
                condition=Condition.UNKNOWN,
                location=None,
                image_urls=(),
                description=None,
                observed_at=observed_at,
            )
        return parse_listing(html, observed_at=observed_at)


# OLX encodes the numeric listing id (the JSON-LD ``sku``) as the base62 ``ID<code>``
# in the detail-page URL. The alphabet is digits, then lowercase, then uppercase —
# e.g. ``11NyQS`` -> 942721214. Decoding here lets the removed-page fallback produce the
# SAME decimal id the parser emits for an active page, so both observations of one
# listing share a single external_id (fix for #26).
_BASE62_ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
_BASE62_INDEX = {char: value for value, char in enumerate(_BASE62_ALPHABET)}


def _base62_to_decimal(code: str) -> str | None:
    """Decode an OLX base62 URL id-code into its decimal ``sku`` string.

    Returns ``None`` if the code is empty or contains a non-base62 character, so the
    caller can fall back rather than emit a wrong identity.
    """
    if not code:
        return None
    number = 0
    for char in code:
        digit = _BASE62_INDEX.get(char)
        if digit is None:
            return None
        number = number * 62 + digit
    return str(number)


def _external_id_from_url(url: str) -> str:
    """Stable external id from an OLX detail URL (…-ID<code>.html) for a gone page.

    The URL carries the base62-encoded listing id; we decode it to the decimal ``sku``
    so a REMOVED observation keys to the same identity as any earlier active observation
    of the same listing (see #26 / spike 0001 "Listing identity & availability"). If the
    URL has no decodable ``ID<code>``, we return an empty id rather than a wrong one.
    """
    path = urlparse(url).path
    marker = path.rsplit("-ID", 1)
    if len(marker) == 2:
        code = marker[1].removesuffix(".html")
        decimal_id = _base62_to_decimal(code)
        if decimal_id is not None:
            return decimal_id
    return ""
