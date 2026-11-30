import pytest

from assistant_core.knowledge import Handbook, Rule


@pytest.fixture
def handbook():
    return Handbook([
        Rule(
            id="H1",
            title="Exam absence",
            text="Quy trình nghỉ thi cuối kỳ yêu cầu nộp medical evidence."
        ),
        Rule(
            id="H2",
            title="Tuition",
            text="Tuition payment deadline is the end of week six."
        ),
    ])


def test_empty_query_returns_none(handbook):
    assert handbook.search("") is None


def test_zero_min_score_does_not_match_empty_query(handbook):
    assert handbook.search("", min_score=0) is None


def test_very_large_query_is_handled(handbook):
    query = "tuition " * 100_000
    result = handbook.search(query)
    assert result is not None
    assert result.id == "H2"


def test_very_large_min_score_returns_none(handbook):
    assert handbook.search("tuition deadline", min_score=10**9) is None


def test_vietnamese_query_matches_rule(handbook):
    result = handbook.search("quy trình nghỉ thi cuối kỳ")
    assert result is not None
    assert result.id == "H1"


def test_wrong_query_type_raises_type_error(handbook):
    with pytest.raises(TypeError):
        handbook.search(123)


def test_wrong_min_score_type_raises_type_error(handbook):
    with pytest.raises(TypeError):
        handbook.search("tuition", min_score="one")
