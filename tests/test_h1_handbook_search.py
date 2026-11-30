"""Lab 8 Homework H1: edge-case tests for AI-assisted Handbook.search."""

from pathlib import Path

import pytest

from assistant_core.knowledge import Handbook

DATA = Path(__file__).resolve().parents[1] / "data"


@pytest.fixture
def handbook() -> Handbook:
    return Handbook.from_json(DATA / "handbook.json")


def test_h1_empty_input(handbook: Handbook) -> None:
    assert handbook.search("") is None
    assert handbook.search("   ") is None


def test_h1_zero_input_and_zero_min_score(handbook: Handbook) -> None:
    assert handbook.search("0") is None
    assert handbook.search("", min_score=0) is None


def test_h1_very_large_input(handbook: Handbook) -> None:
    assert handbook.search("thesis " + "x" * 50_000) is not None
    assert handbook.search("z" * 50_000) is None


def test_h1_vietnamese_text(handbook: Handbook) -> None:
    # Should handle Unicode/Vietnamese cleanly without crashing
    assert handbook.search("đăng ký khóa luận tốt nghiệp") is None


def test_h1_wrong_type(handbook: Handbook) -> None:
    with pytest.raises((TypeError, AttributeError)):
        handbook.search(None)  # type: ignore[arg-type]
    with pytest.raises((TypeError, AttributeError)):
        handbook.search(12345)  # type: ignore[arg-type]
