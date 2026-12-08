# debug-011: A valid promo code is rejected

Category: Logic error · Lesson: 11 Comparison operators

## Problem

Shoppers who type `save10` get "Invalid code" even though SAVE10 is a valid promotion.

## Reproduce

1. Press **Run Code**.
2. Log the typed code and the valid code side by side.
3. Compare them character by character.

**Expected:** Code accepted

**Actual:** Invalid code

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
