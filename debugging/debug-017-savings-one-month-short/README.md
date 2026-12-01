# debug-017: The savings plan stops one month early

Category: Logic error · Lesson: 17 While and do-while loops

## Problem

The app says the $500 goal is reached, but the balance it prints is below $500.

## Reproduce

1. Press **Run Code**.
2. Compare the balance with the goal.
3. Trace the condition for each month.

**Expected:** Month 5: $500

**Actual:** Month 4: $400

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
