"""Tests for the OLX client's access guards (no network)."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

import httpx
import pytest

from grail.adapters.olx import Availability, OlxClient, parse_listing
from grail.adapters.olx.client import (
    DisallowedUrlError,
    _assert_allowed,
    _base62_to_decimal,
    _external_id_from_url,
)

FIXTURES = Path(__file__).parent / "fixtures"
OBSERVED_AT = datetime(2026, 12, 17, 15, 0, tzinfo=UTC)
# Real listing from spike 0001: URL id-code ``11NyQS`` -> decimal sku 942721214.
LISTING_URL = (
    "https://www.olx.ua/d/uk/obyavlenie/"
    "lenovo-16gb-rtx-3050ti-r5-5600h-ssd-512gb-120hz-groviy-noutbuk-ID11NyQS.html"
)
LISTING_SKU = "942721214"


@pytest.mark.parametrize(
    "url",
    [
        "https://www.olx.ua/uk/elektronika/noutbuki-i-aksesuary/",
        "https://www.olx.ua/d/uk/obyavlenie/foo-ID11NyQS.html",
    ],
)
def test_permitted_paths_pass(url: str) -> None:
    _assert_allowed(url)  # must not raise


@pytest.mark.parametrize(
    "url",
    [
        "https://www.olx.ua/uk/list/q-iphone/?q=iphone",  # robots-disallowed q=
        "https://www.olx.ua/uk/search/laptops/",  # robots-disallowed */search/
        "https://www.olx.ua/api/v1/offers/metadata/",  # robots-disallowed api
        "https://example.com/d/uk/obyavlenie/foo-ID1.html",  # wrong host
    ],
)
def test_disallowed_paths_rejected(url: str) -> None:
    with pytest.raises(DisallowedUrlError):
        _assert_allowed(url)


def test_external_id_from_url_decodes_base62_to_decimal_sku() -> None:
    # The URL id-code is base62; decoding it yields the decimal sku the parser emits for
    # an active page, so both paths agree on identity (#26).
    assert _external_id_from_url(LISTING_URL) == LISTING_SKU
    assert _external_id_from_url("https://www.olx.ua/d/uk/obyavlenie/no-id-here") == ""


def test_base62_decoder() -> None:
    assert _base62_to_decimal("11NyQS") == "942721214"
    assert _base62_to_decimal("") is None
    assert _base62_to_decimal("has space") is None  # non-base62 char -> no wrong id


class _StubTransport(httpx.BaseTransport):
    """Returns a fixed status/body for every request, so tests never hit the network."""

    def __init__(self, status_code: int) -> None:
        self._status_code = status_code

    def handle_request(self, request: httpx.Request) -> httpx.Response:
        return httpx.Response(self._status_code)


def _client_returning(status_code: int) -> OlxClient:
    transport = _StubTransport(status_code)
    return OlxClient(
        min_interval_seconds=0.0,
        client=httpx.Client(transport=transport),
    )


def test_active_and_removed_observations_share_one_external_id() -> None:
    """A listing's active and removed observations must key to the same identity (#26).

    The active page is parsed from JSON-LD (external_id = decimal ``sku``); the removed
    page is a 404 with no JSON-LD, so the id is recovered from the URL. Before the
    base62 fix these diverged (decimal sku vs. raw ``ID11NyQS`` code); now they match.
    """
    active = parse_listing(
        (FIXTURES / "listing_active.html").read_text(encoding="utf-8"),
        observed_at=OBSERVED_AT,
    )

    with _client_returning(404) as client:
        removed = client.get_observation(LISTING_URL)

    assert active.external_id == LISTING_SKU
    assert removed.availability is Availability.REMOVED
    assert removed.external_id == active.external_id  # same listing, one identity


def test_service_unavailable_propagates_http_status_error() -> None:
    with (
        _client_returning(503) as client,
        pytest.raises(httpx.HTTPStatusError) as exc_info,
    ):
        client.get_observation(LISTING_URL)

    assert exc_info.value.response.status_code == 503
