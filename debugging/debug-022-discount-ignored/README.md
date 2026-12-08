# debug-022: The discount argument is ignored

Category: Logic error · Lesson: 22 Parameters and arguments

## Problem

Calling `finalPrice(80, 0.25)` still charges the default 10% discount.

## Reproduce

1. Press **Run Code**.
2. Log the discount parameter inside the function.
3. Compare it with the argument passed.

**Expected:** Final: $60

**Actual:** Final: $72

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
