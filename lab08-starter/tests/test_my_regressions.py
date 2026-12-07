"""Lab 8 Part E: turn YOUR Week-7 failures into regression tests.

Write at least three tests. Each one must:
  - have a name that says what went wrong, e.g. test_empty_sources_does_not_crash_ui
  - FAIL on the old code (check by temporarily undoing your fix), and PASS after the fix.
Use the fixtures `service`, `settings` from conftest.py, or build a TestClient like tests/test_security.py.
"""
from assistant_core.models import Message
from assistant_core.service import build_service
from ui.logic import FEEDBACK_HELP, FEEDBACK_LABELS


def test_example_greeting_still_works(service):
    """Example: a control case that must never break."""
    assert "Hello" in service.handle(Message(text="hi")).answer


def test_retake_number_as_word(service):
    """BUG-7: 'two retakes' was ignored and the total was too low."""
    r = service.handle(Message(text="tuition for 18 credits and two retakes"))
    assert "9,450,000" in r.answer
    assert "8,100,000" not in r.answer


def test_thesis_eligibility_mentions_both_requirements(service):
    """Lab 7 obs #1: thesis eligibility answer must clearly list both credits and GPA."""
    r = service.handle(Message(text="Can I register my thesis with 118 credits?"))
    assert "120" in r.answer
    assert "2.0" in r.answer
    assert "BOTH" in r.answer or ("Credits:" in r.answer and "GPA:" in r.answer)


def test_lost_card_includes_building_and_hours(settings):
    """Lab 7 obs #2: lost card answer must include building/floor context and hours."""
    svc = build_service(settings)
    r = svc.handle(Message(text="I lost my student card"))
    assert "I.102" in r.answer
    assert "Building I" in r.answer


def test_feedback_buttons_have_clear_labels():
    """Lab 7 obs #3: feedback buttons must have descriptive labels and per-reply help text."""
    assert len(FEEDBACK_LABELS) == 2
    assert "Helpful" in FEEDBACK_LABELS[0]
    assert "Not helpful" in FEEDBACK_LABELS[1]
    assert "reply" in FEEDBACK_HELP.lower()
