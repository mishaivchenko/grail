"""Normalized types emitted by the OLX adapter.

These mirror DOMAIN_MODEL §8.3 (ListingObservation): an immutable observation of a
listing at a known point in time, carrying a stable external identity, price, and an
availability signal. All marketplace content is treated as untrusted input (ADR-0005);
the parser normalizes it into these typed values and never executes it.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from enum import StrEnum


class Availability(StrEnum):
    """Observable availability of a listing, distinct from "the page loaded"."""

    IN_STOCK = "in_stock"
    OUT_OF_STOCK = "out_of_stock"
    REMOVED = "removed"
    UNKNOWN = "unknown"

    @classmethod
    def from_schema_org(cls, url: str | None) -> Availability:
        """Map a schema.org availability URL (e.g. .../InStock) to our enum."""
        if not url:
            return cls.UNKNOWN
        token = url.rstrip("/").rsplit("/", 1)[-1].lower()
        return {
            "instock": cls.IN_STOCK,
            "outofstock": cls.OUT_OF_STOCK,
            "soldout": cls.OUT_OF_STOCK,
            "discontinued": cls.REMOVED,
        }.get(token, cls.UNKNOWN)


class Condition(StrEnum):
    """Normalized product condition."""

    NEW = "new"
    USED = "used"
    UNKNOWN = "unknown"

    @classmethod
    def from_schema_org(cls, url: str | None) -> Condition:
        if not url:
            return cls.UNKNOWN
        token = url.rstrip("/").rsplit("/", 1)[-1].lower()
        if token == "newcondition":
            return cls.NEW
        if token in {"usedcondition", "refurbishedcondition", "damagedcondition"}:
            return cls.USED
        return cls.UNKNOWN


@dataclass(frozen=True, slots=True)
class ListingObservation:
    """An immutable snapshot of one OLX listing at a known observation time."""

    source: str
    external_id: str
    canonical_url: str
    title: str
    price: Decimal | None
    currency: str | None
    availability: Availability
    condition: Condition
    location: str | None
    image_urls: tuple[str, ...]
    description: str | None
    observed_at: datetime
