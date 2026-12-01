# debug-037: The cart total is NaN when used as a callback

Category: this binding · Lesson: 37 Properties, methods and dynamic keys

## Problem

`cart.total()` works on its own, but passing `cart.total` to a helper that calls it prints NaN.

## Reproduce

1. Press **Run Code**.
2. Log this inside total.
3. Compare calling cart.total() with calling the function on its own.

**Expected:** Total: 30

**Actual:** Total: NaN

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
