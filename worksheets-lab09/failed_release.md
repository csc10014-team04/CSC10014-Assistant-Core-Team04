# Lab 9 homework — simulate a failed release

1. Create a branch `test/failed-release`.
2. Break something on purpose (choose one):
   - change an expected value in a test so it fails, or
   - put a wrong type in `.env.example` and a test that loads it, or
   - add a ruff error (an unused import).
3. Open a pull request. Watch GitHub Actions.

| Question | Your answer |
|---|---|
| Which job failed? At which step? | Job `test`, step `Lint` (`ruff check .`) |
| Paste the key error line from the log | `src/assistant_api/main.py:1:8: F401 [*] `os` imported but unused` |
| Did the `docker` job run? Why / why not? | No, it was skipped: it has `needs: test` and `test` failed |
| Could this change be merged with branch protection on? | No: the required check `test` is red, so the PR cannot be merged |
| How did you fix it (commit link)? | Reverted the unused import: https://github.com/csc10014-team04/CSC10014-Assistant-Core-Team04/commit/1818bf3 |

Screenshot of the red run and of the green run after the fix.

Red run (PR #35): https://github.com/csc10014-team04/CSC10014-Assistant-Core-Team04/actions/runs/47838308290
Green run after the fix: https://github.com/csc10014-team04/CSC10014-Assistant-Core-Team04/actions/runs/47838587130

![Red run](images/ci-red.png)

![Green run after the fix](images/ci-green-after-fix.png)
