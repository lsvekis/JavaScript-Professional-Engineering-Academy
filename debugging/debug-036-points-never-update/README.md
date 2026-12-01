# debug-036: Loyalty points never update

Category: Typo · Lesson: 36 Creating JavaScript objects

## Problem

After a purchase the customer should have 150 points, but the screen still shows 100.

## Reproduce

1. Press **Run Code**.
2. Log the whole customer object after the update.
3. Compare the property names.

**Expected:** Points: 150

**Actual:** Points: 100

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
