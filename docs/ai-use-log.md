# AI use log

One row per use of an AI coding assistant. Never paste secrets or personal data into an AI tool.

| Date | Lab | Tool | Prompt (short) | What I kept | What I changed or rejected |
|---|---|---|---|---|---|
| 2026-10 | Lab 3 | AI coding assistant | extend the service with an exam-absence answer from the handbook | routing through `Handbook.search` | removed a hard-coded answer, removed full-message logging, replaced a live-network test with an offline one (see `lab3/ai_extension_review.md`) |
| 2026-11 | Lab 1-4 repo clean-up | Claude Code | merge Labs 1-4 into one repository layout; add `GET /v1/offices` with tests | layout, README, templates, endpoint | reviewed by the author before commit |
| 2026-11 | Lab 8 (H1) | pytest edge-case audit | tested `Handbook.search` with 5 edge cases (empty, zero, 50k chars, Vietnamese, wrong types) | kept `Handbook.search` (5/5 passed; handles Unicode & large input safely, raises AttributeError on non-str) | added `tests/test_h1_handbook_search.py` |
