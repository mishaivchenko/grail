"""Contract tests for the OLX listing parser, from captured fixtures (spike 0001)."""

from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

import pytest

from grail.adapters.olx import (
    Availability,
    Condition,
    ListingParseError,
    parse_listing,
)

FIXTURES = Path(__file__).parent / "fixtures"
OBSERVED_AT = datetime(2026, 12, 17, 15, 0, tzinfo=UTC)


def _fixture(name: str) -> str:
    return (FIXTURES / name).read_text(encoding="utf-8")


def test_parses_active_listing_into_observation() -> None:
    obs = parse_listing(_fixture("listing_active.html"), observed_at=OBSERVED_AT)

    assert obs.source == "olx"
    assert obs.external_id == "942721214"  # stable sku, not the URL slug
    assert obs.canonical_url.endswith("ID11NyQS.html")
    assert obs.price == Decimal("28000")
    assert obs.currency == "UAH"
    assert obs.availability is Availability.IN_STOCK
    assert obs.condition is Condition.USED
    assert obs.location == "Тернопіль"
    assert len(obs.image_urls) == 5
    assert obs.title.startswith("Lenovo")
    assert obs.observed_at == OBSERVED_AT


def test_removed_page_has_no_product_jsonld() -> None:
    with pytest.raises(ListingParseError):
        parse_listing(_fixture("listing_removed.html"), observed_at=OBSERVED_AT)


def test_malformed_jsonld_block_is_skipped_not_fatal() -> None:
    html = (
        '<script type="application/ld+json">{ this is not json </script>'
        '<script type="application/ld+json">'
        '{"@type":"Product","sku":"1","url":"https://www.olx.ua/d/x-ID1.html",'
        '"name":"x","offers":{"@type":"Offer","price":10,"priceCurrency":"UAH"}}'
        "</script>"
    )
    obs = parse_listing(html, observed_at=OBSERVED_AT)
    assert obs.external_id == "1"
    assert obs.price == Decimal("10")


def test_product_in_jsonld_array_is_parsed() -> None:
    html = (
        '<script type="application/ld+json">'
        '[{"@type":"BreadcrumbList","name":"Category"},'
        '{"@type":"Product","sku":"123","url":"https://www.olx.ua/d/x-ID1.html",'
        '"name":"Example product"}]'
        "</script>"
    )

    obs = parse_listing(html, observed_at=OBSERVED_AT)

    assert obs.external_id == "123"
    assert obs.title == "Example product"


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("https://schema.org/InStock", Availability.IN_STOCK),
        ("https://schema.org/OutOfStock", Availability.OUT_OF_STOCK),
        ("https://schema.org/SoldOut", Availability.OUT_OF_STOCK),
        ("https://schema.org/Discontinued", Availability.REMOVED),
        (None, Availability.UNKNOWN),
        ("https://schema.org/Weird", Availability.UNKNOWN),
    ],
)
def test_availability_mapping(url: str | None, expected: Availability) -> None:
    assert Availability.from_schema_org(url) is expected


def test_listing_without_id_is_rejected() -> None:
    html = (
        '<script type="application/ld+json">'
        '{"@type":"Product","name":"x","offers":{"@type":"Offer"}}'
        "</script>"
    )
    with pytest.raises(ListingParseError):
        parse_listing(html, observed_at=OBSERVED_AT)


def test_non_numeric_offer_price_is_parsed_as_none() -> None:
    html = (
        '<script type="application/ld+json">'
        '{"@type":"Product","sku":"123","url":"https://www.olx.ua/d/x-ID1.html",'
        '"name":"Example product","offers":{"@type":"Offer","price":"negotiable",'
        '"priceCurrency":"UAH"}}'
        "</script>"
    )

    obs = parse_listing(html, observed_at=OBSERVED_AT)

    assert obs.price is None
    assert obs.external_id == "123"
    assert obs.title == "Example product"


def test_missing_offer_price_is_parsed_as_none() -> None:
    html = (
        '<script type="application/ld+json">'
        '{"@type":"Product","sku":"123","url":"https://www.olx.ua/d/x-ID1.html",'
        '"name":"Example product","offers":{"@type":"Offer","priceCurrency":"UAH"}}'
        "</script>"
    )

    obs = parse_listing(html, observed_at=OBSERVED_AT)

    assert obs.price is None
