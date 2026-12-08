# debug-071: Shipping is free for everyone

Category: Separation of concerns · Lesson: 71 Separating data, logic and presentation

## Problem

Free shipping should start at $50, but every order gets it. The rule reads the subtotal from the page.

## Reproduce

1. Press **Run Code**.
2. Log the number the rule computes.
3. Ask what Number("$32.00") gives.

**Expected:** free shipping: false

**Actual:** free shipping: true

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
