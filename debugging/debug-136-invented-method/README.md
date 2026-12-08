# debug-136: The suggested method does not exist

Category: AI-assisted development · Lesson: 136 Using AI as a coding partner

## Problem

An assistant suggested code to get the most recent booking. It crashes with a TypeError.

## Reproduce

1. Press **Run Code**.
2. Read the error message.
3. Check whether the method exists on arrays.

**Expected:** latest: wed

**Actual:** TypeError: bookings.last is not a function

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
