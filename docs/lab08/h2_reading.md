# Lab 8 Homework H2 — Reading (OWASP Top 10 for LLM Applications)

- **Attack not previously considered**: Indirect prompt injection hidden inside retrieved documents or external text (where untrusted content attempts to override the system prompt during context assembly).
- **Layer that stops it**: Our system prompt instruction ("answer only from sources"), the RAG grounding check that rejects unretrieved or invented citations, and deterministic code-only fee computation (`tools.py`) prevent injected instructions from altering answers or calculations.
