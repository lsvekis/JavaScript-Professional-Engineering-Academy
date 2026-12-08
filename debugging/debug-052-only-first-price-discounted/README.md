# debug-052: The sale discount crashes the page

Category: Selection · Lesson: 52 Selecting elements

## Problem

The sale script should take 10% off every price, but it stops with a TypeError and no price changes.

## Reproduce

1. Press **Run Code**.
2. Read the error message.
3. Log what `prices` holds.

**Expected:** 9.00, 18.00, 36.00

**Actual:** TypeError: prices.forEach is not a function

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
