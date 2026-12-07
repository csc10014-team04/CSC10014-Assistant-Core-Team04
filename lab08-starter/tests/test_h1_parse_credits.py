"""Lab 8 Homework H1: edge-case tests for `parse_credits`."""

import pytest

from assistant_core.errors import InvalidRequest
from assistant_core.tools import parse_credits


def test_h1_empty_input():
    with pytest.raises(InvalidRequest):
        parse_credits("")
    with pytest.raises(InvalidRequest):
        parse_credits("   ")


def test_h1_zero_values():
    assert parse_credits("18 credits and 0 retake") == (18, 0)
    assert parse_credits("0 credits") == (0, 0)


def test_h1_very_large_values():
    assert parse_credits("999999999 credits and 100000 retake") == (999999999, 100000)


def test_h1_vietnamese_text():
    assert parse_credits("học phí 18 tín chỉ") == (18, 0)
    assert parse_credits("học phí 18 tín chỉ và 2 học lại") == (18, 2)


@pytest.mark.parametrize("bad_input", [None, 123, ["18 credits"], {"credits": 18}])
def test_h1_wrong_types(bad_input):
    with pytest.raises(InvalidRequest):
        parse_credits(bad_input)
