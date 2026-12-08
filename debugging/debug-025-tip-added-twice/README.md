# debug-025: The tip is added twice

Category: Integration error · Lesson: 25 Combining functions into applications

## Problem

Each helper works on its own, but the combined calculator charges $60 on a $40 bill with a 25% tip.

## Reproduce

1. Press **Run Code**.
2. Test totalWithTip(40, 25) on its own.
3. Check what each function expects as input.

**Expected:** Total: $50.00

**Actual:** Total: $60.00

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
