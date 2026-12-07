# AI-Use Log

## Lab 8 — H1: Prove it, or replace it

- **Target function:** `parse_credits(text: str) -> tuple[int, int]` in `src/assistant_core/tools.py`
- **Test file:** `tests/test_h1_parse_credits.py`
- **Edge cases tested:**
  1. Empty / whitespace-only input (`""`, `"   "`) -> raises `InvalidRequest` (passed).
  2. Zero values (`"18 credits and 0 retake"`, `"0 credits"`) -> returns `(18, 0)` and `(0, 0)` (passed).
  3. Very large values (`"999999999 credits and 100000 retake"`) -> returns `(999999999, 100000)` (passed).
  4. Vietnamese text (`"học phí 18 tín chỉ"`, `"học phí 18 tín chỉ và 2 học lại"`) -> initially failed on `"2 học lại"` because only `"retake"` was matched.
  5. Wrong types (`None`, `123`, `["18 credits"]`, `{"credits": 18}`) -> initially failed with `TypeError` instead of `InvalidRequest`.
- **Outcome:** Fixed `parse_credits` to validate `isinstance(text, str)` (raising `InvalidRequest` on wrong types) and match `(?:retake|học lại)` for Vietnamese retake queries. All 5 H1 edge-case tests now pass.
