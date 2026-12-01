# debug-006: The loyalty points never increase

Category: Logic error · Lesson: 6 Variables with let and const

## Problem

A loyalty program should add 50 points per purchase. After three purchases the balance still shows 100.

## Reproduce

1. Press **Run Code** and read the final balance.
2. Compare it with the expected 250.
3. Look at each line that should change the balance.

**Expected:** Points: 250

**Actual:** Points: 100

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
