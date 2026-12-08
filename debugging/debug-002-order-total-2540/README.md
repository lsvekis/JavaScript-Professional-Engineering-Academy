# debug-002: The order total says 2540

Category: Type mix-up · Lesson: 2 Your first JavaScript program

## Problem

A checkout script copies the book price from a form field and adds the shipping cost. Customers see an order total of 2540 instead of 65.

## Reproduce

1. Press **Run Code**.
2. Compare the printed total with the expected 65.
3. Look at how each value is written on lines 1 and 2.

**Expected:** Order total: 65

**Actual:** Order total: 2540

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
