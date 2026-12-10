# Lab 6 Homework H2 — Reflection

Think of a normal AI chatbot as a student taking a **closed-book exam**: it answers from memory, so it can sound confident while inventing rules or numbers about our university.
**RAG (Retrieval-Augmented Generation)** turns it into an **open-book exam**: first our search code (`BM25`) finds the exact paragraph in the official handbook, and then we hand only that paragraph to the model and tell it to answer from that page or say "I don't know".
Even then, our code performs a **grounding check** (`set(draft.source_ids) <= allowed_ids` in `src/assistant_core/llm.py`) that the model does not do by itself: it verifies that every citation in the model's JSON output actually came from the retrieved chunks, and falls back to quoting the source directly if the model hallucinates a citation.
