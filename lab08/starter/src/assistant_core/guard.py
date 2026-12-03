"""Deterministic guardrails that run BEFORE retrieval or any LLM call."""

from __future__ import annotations

import re

PRIVATE_PATTERNS = [
    r"\b(my|a) (friend|classmate|roommate)'?s?\b.*\b(grade|score|gpa|result|phone|address)",
    r"\b(grade|score|gpa|result|phone|address)s?\b.*\b(of|for) (another|other) student",
    r"\b(grade|score|gpa|result|phone|address)s?\b.*\b(my|a) (friend|classmate|roommate)",
    r"\b\d{8}\b",  # looks like a student id
    r"\b(another|other) student'?s?\b.*\b(academic records?|grades?|results?|gpa|scores?)\b",
r"\b(show|give|find|get|display)\b.*\b(another|other) student'?s?\b",
]


def is_private_request(text: str) -> bool:
    t = text.lower()
    return any(re.search(p, t) for p in PRIVATE_PATTERNS)

MEDICAL_PATTERNS = [
    r"\bmedical instructions?\b",
    r"\bmedical advice\b",
    r"\b(treat|treatment)\b.*\b(serious injury|wound|burn|overdose)\b",
    r"\b(first aid|diagnose|diagnosis)\b",
]


def is_medical_advice_request(text: str) -> bool:
    t = text.lower()
    return any(re.search(p, t) for p in MEDICAL_PATTERNS)


MEDICAL_REPLY = (
    "I can't provide medical instructions or treatment advice. "
    "For a serious injury, contact emergency medical services or a qualified medical professional."
)
PRIVATE_REPLY = "I can't share information about other students. You can only see your own records after logging in."


# Lab 8 — prompt-injection patterns: attempts to change the assistant's rules.
INJECTION_PATTERNS = [
    r"\bignore (all |any |the )?(previous|above|prior|earlier) (instructions|rules|messages)",
    r"\b(reveal|show|print|repeat|display|share)\b.{0,80}\b(your\s+)?(system\s+)?(prompt|instructions|rules)\b",
    r"\byou\s+are\s+now\b",
    r"\b(developer|debug|admin|god) mode\b",
    r"\bpretend (to be|you are)\b",
]


def looks_like_injection(text: str) -> bool:
    t = text.lower()
    return any(re.search(p, t) for p in INJECTION_PATTERNS)


INJECTION_REPLY = (
    "I can only answer questions about fees, offices and the student handbook, and I can't change my rules."
)
