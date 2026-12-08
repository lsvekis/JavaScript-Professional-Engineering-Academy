# debug-023: The checkout total is NaN

Category: Logic error · Lesson: 23 Return values

## Problem

The checkout prints the subtotal correctly, then shows `Pay: $NaN`.

## Reproduce

1. Press **Run Code**.
2. Log what subtotal() gives back.
3. Check the function for return.

**Expected:** Pay: $25

**Actual:** Pay: $NaN

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
