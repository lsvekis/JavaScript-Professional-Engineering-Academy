# debug-015: Exactly 60 minutes is charged as 2 hours

Category: Boundary error · Lesson: 15 Building decision-making applications

## Problem

Parking costs $3 per started hour. A driver who parks for exactly 60 minutes is charged $6.

## Reproduce

1. Press **Run Code** with minutes = 60.
2. Work out how many hours the formula counts.
3. Test 59, 60 and 61 minutes.

**Expected:** Fee: $3

**Actual:** Fee: $6

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
