# debug-008: The discounted price shows NaN

Category: Type error · Lesson: 8 Numbers and mathematical operations

## Problem

A sale page should show the price after a 20% discount: 80. It shows NaN.

## Reproduce

1. Press **Run Code** and read the output.
2. Log each variable used in the calculation.
3. Find the first value that is not a number.

**Expected:** Sale price: 80

**Actual:** Sale price: NaN

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
