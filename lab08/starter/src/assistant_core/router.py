
"""Decide which capability handles a message. Rules first — no AI needed."""

from __future__ import annotations

import re

from assistant_core.models import Intent

GREETINGS = frozenset({"hi", "hello", "hey", "xin chao"})
OFFICE_LOCATION_WORDS = (
    "where",
    "location",
    "address",
    "room",
    "office",
    "opening hours",
    "open",
    "hours",
)


def route(text: str, office_names: set[str]) -> Intent:
    t = text.lower().strip().rstrip("?!.")
    if t in GREETINGS:
        return Intent.GREETING

    has_credit_quantity = re.search(r"\b\d+\s+credits?\b", t) is not None
    has_fee_context = any(word in t for word in ("tuition", "fee", "retake"))
    if has_credit_quantity and has_fee_context:
        return Intent.FEE

    asks_office_location = any(word in t for word in OFFICE_LOCATION_WORDS)
    mentions_office = any(name in t for name in office_names)
    if asks_office_location and mentions_office:
        return Intent.OFFICE

    return Intent.RULE
