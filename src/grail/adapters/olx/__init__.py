"""OLX (Ukraine) retrieval adapter — seed from spike 0001.

Deterministic retrieval of OLX listing facts (ADR-0005): the client fetches
robots-permitted pages and the parser normalizes embedded schema.org JSON-LD into typed
observations. Language models never retrieve here.
"""

from .client import (
    DisallowedUrlError,
    ListingRemovedError,
    OlxClient,
)
from .models import Availability, Condition, ListingObservation
from .parser import SOURCE, ListingParseError, parse_listing

__all__ = [
    "SOURCE",
    "Availability",
    "Condition",
    "DisallowedUrlError",
    "ListingObservation",
    "ListingParseError",
    "ListingRemovedError",
    "OlxClient",
    "parse_listing",
]
