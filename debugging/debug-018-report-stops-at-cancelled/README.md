# debug-018: The sales report stops at a cancelled order

Category: Logic error · Lesson: 18 Break and continue

## Problem

The daily revenue is far too low. Orders after the first cancelled one are never counted.

## Reproduce

1. Press **Run Code**.
2. Log each order as it is processed.
3. Find where the loop ends.

**Expected:** Revenue: 95

**Actual:** Revenue: 40

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
