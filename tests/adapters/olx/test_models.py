"""Contract tests for normalized OLX model mappings."""

from __future__ import annotations

import pytest

from grail.adapters.olx import Condition


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("https://schema.org/NewCondition", Condition.NEW),
        ("https://schema.org/UsedCondition", Condition.USED),
        ("https://schema.org/RefurbishedCondition", Condition.USED),
        ("https://schema.org/DamagedCondition", Condition.USED),
        ("https://schema.org/Weird", Condition.UNKNOWN),
        (None, Condition.UNKNOWN),
    ],
)
def test_condition_mapping(url: str | None, expected: Condition) -> None:
    assert Condition.from_schema_org(url) is expected
