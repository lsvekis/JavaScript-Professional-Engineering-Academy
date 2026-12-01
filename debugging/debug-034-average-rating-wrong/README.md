# debug-034: The average rating is far too high

Category: Logic error · Lesson: 34 reduce and aggregation

## Problem

Reviews of 4, 5 and 3 stars should average 4, but the product page shows 5.33.

## Reproduce

1. Press **Run Code**.
2. Log the accumulator in each call.
3. Check what the first accumulator is.

**Expected:** Average: 4.00

**Actual:** Average: 5.33

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
