import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "practice"))

from grades_utils import add_grade, average, top_n


def test_bug1_empty_average_returns_zero():
    assert average([]) == 0.0


def test_bug2_top_n_returns_requested_count():
    scores = {"An": 9, "Binh": 7, "Chi": 8}

    assert top_n(scores, 3) == ["An", "Chi", "Binh"]
    assert top_n(scores, 1) == ["An"]


def test_bug3_new_grade_books_are_independent():
    first_book = add_grade("An", 8.0)
    second_book = add_grade("Binh", 6.0)

    assert first_book == {"An": [8.0]}
    assert second_book == {"Binh": [6.0]}
    assert first_book is not second_book