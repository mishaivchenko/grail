"""Parse an OLX listing page into a normalized observation.

Retrieval facts come from the embedded ``schema.org`` JSON-LD ``Product``/``Offer``
block — a standards-based contract that is markedly less fragile than scraping CSS
classes or ``data-testid`` attributes (spike 0001). The HTML is untrusted: we extract
the JSON-LD with a bounded search, parse it as data (``json.loads``, never ``eval``),
and defensively read fields.
"""

from __future__ import annotations

import json
import re
from datetime import datetime
from decimal import Decimal, InvalidOperation
from typing import cast

from .models import Availability, Condition, ListingObservation

SOURCE = "olx"

_LD_JSON_RE = re.compile(
    r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',
    re.DOTALL | re.IGNORECASE,
)

# JSON-LD is untrusted, dynamically typed data. We treat each parsed value as ``object``
# and narrow explicitly as we read, so strict type checking stays honest about shape.
type JsonValue = object
type JsonDict = dict[str, JsonValue]


class ListingParseError(ValueError):
    """Raised when a page lacks a parseable OLX listing (e.g. removed / 404 page)."""


def _as_dict(value: JsonValue) -> JsonDict | None:
    """Narrow an untrusted JSON value to a string-keyed mapping, or ``None``.

    ``json.loads`` can only produce ``dict[str, ...]`` for objects, so the cast after
    the ``isinstance`` check is sound; it just gives the unknown values a concrete
    ``object`` element type for strict checking.
    """
    return cast(JsonDict, value) if isinstance(value, dict) else None


def _iter_jsonld(html: str) -> list[JsonValue]:
    docs: list[JsonValue] = []
    for raw in _LD_JSON_RE.findall(html):
        try:
            parsed: JsonValue = json.loads(raw.strip())
        except json.JSONDecodeError:
            continue  # skip malformed blocks rather than failing the whole parse
        docs.append(parsed)
    return docs


def _find_product(html: str) -> JsonDict:
    for doc in _iter_jsonld(html):
        # A JSON-LD block is either a single node or a list of nodes.
        candidates: list[JsonValue] = (
            cast(list[JsonValue], doc) if isinstance(doc, list) else [doc]
        )
        for node in candidates:
            mapping = _as_dict(node)
            if mapping is not None and mapping.get("@type") == "Product":
                return mapping
    raise ListingParseError("no schema.org Product JSON-LD found on page")


def _get_str(node: JsonDict, key: str) -> str | None:
    """Return a trimmed string value for ``key``, or ``None`` if absent/non-string."""
    value = node.get(key)
    return str(value).strip() if value else None


def _to_decimal(value: JsonValue) -> Decimal | None:
    if value is None or value == "":
        return None
    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError):
        return None


def parse_listing(html: str, *, observed_at: datetime) -> ListingObservation:
    """Parse listing HTML into a :class:`ListingObservation`.

    ``observed_at`` is supplied by the caller (the client stamps it at fetch time) so
    the parser stays pure and deterministic.
    """
    product = _find_product(html)
    offer: JsonDict = _as_dict(product.get("offers")) or {}

    external_id = _get_str(product, "sku") or ""
    canonical_url = _get_str(product, "url") or ""
    if not external_id or not canonical_url:
        raise ListingParseError("listing is missing a stable id or canonical url")

    area = _as_dict(offer.get("areaServed"))
    location = _get_str(area, "name") if area is not None else None

    images = product.get("image")
    image_urls: tuple[str, ...]
    if isinstance(images, list):
        items = cast(list[JsonValue], images)
        image_urls = tuple(i for i in items if isinstance(i, str))
    elif isinstance(images, str):
        image_urls = (images,)
    else:
        image_urls = ()

    availability = offer.get("availability")
    condition = offer.get("itemCondition")

    return ListingObservation(
        source=SOURCE,
        external_id=external_id,
        canonical_url=canonical_url,
        title=_get_str(product, "name") or "",
        price=_to_decimal(offer.get("price")),
        currency=_get_str(offer, "priceCurrency"),
        availability=Availability.from_schema_org(
            availability if isinstance(availability, str) else None
        ),
        condition=Condition.from_schema_org(
            condition if isinstance(condition, str) else None
        ),
        location=location,
        image_urls=image_urls,
        description=_get_str(product, "description"),
        observed_at=observed_at,
    )
