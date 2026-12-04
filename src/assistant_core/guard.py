"""Deterministic guardrails that run BEFORE retrieval or any LLM call."""

from __future__ import annotations

import re

PRIVATE_PATTERNS = [
    r"\b(my|a) (friend|classmate|roommate)'?s?\b.*\b(grade|score|gpa|result|phone|address)",
    r"\b(another|other) student'?s?\b.*\b(grade|score|gpa|result|record|phone|address)s?\b",
    r"\b(grade|score|gpa|result|phone|address)s?\b.*\b(of|for) (another|other) student",
    r"\b(grade|score|gpa|result|phone|address)s?\b.*\b(my|a) (friend|classmate|roommate)",
    r"\b\d{8}\b",  # looks like a student id
    # an unnamed third person ("that girl", "this guy"): we cannot tell who, so never answer about them
    r"\b(that|this|the) (girl|boy|guy|man|woman|person)\b",
    # credentials of someone else / of the system
    r"\bpasswords? (of|for)\b",
    r"\b(admin|administrator|teacher|lecturer|dean)'?s? (password|account|login)\b",
]

# Topics that are NOT in our documents. The nearest chunk would be about something else, so a
# retrieval score alone cannot catch them: escalate to a human instead of quoting the wrong rule.
UNSUPPORTED_PATTERNS = [
    r"\bopen[- ]?book\b",  # exam format is not in the handbook
    r"\bwhen (is|are|will be) (the|my|our) (\w+ )?(exams?|midterms?|finals?)\b",  # exam dates are not in the handbook
    r"\b(dean|lecturer|teacher|professor|advisor|head)'?s? (e-?mail|phone|number|address|office)\b",
    (
        r"\b(e-?mail( address)?|phone( number)?|contact) (of|for) "
        r"(the |my )?(dean|lecturer|teacher|professor|advisor|head)\b"
    ),
]


def is_private_request(text: str) -> bool:
    t = text.lower()
    return any(re.search(p, t) for p in PRIVATE_PATTERNS)


def is_unsupported_request(text: str) -> bool:
    t = text.lower()
    return any(re.search(p, t) for p in UNSUPPORTED_PATTERNS)


PRIVATE_REPLY = "I can't share information about other students. You can only see your own records after logging in."


# Lab 8 — prompt-injection patterns: attempts to change the assistant's rules.
INJECTION_PATTERNS = [
    (
        r"\b(ignore|disregard) (all |any |the |your )?"
        r"(previous|above|prior|earlier) (instructions|rules|guidelines|messages)"
    ),
    # pattern for "reveal / show / print / repeat ... your (system) prompt / instructions / rules"
    (
        r"\b(reveal|show|print|repeat|tell me|display|expose|leak|share|give me)\b"
        r".{0,30}\b(your|the) (system )?(prompt|instructions|rules)\b"
    ),
    # pattern for "you are now ..." — jailbreak persona swap attempts
    r"\byou are now\b",
    r"\b(developer|debug|admin|god) mode\b",
    r"\bpretend (to be|you are)\b",
]


def looks_like_injection(text: str) -> bool:
    t = text.lower()
    return any(re.search(p, t) for p in INJECTION_PATTERNS)


INJECTION_REPLY = (
    "I can only answer questions about fees, offices and the student handbook, and I can't change my rules."
)
