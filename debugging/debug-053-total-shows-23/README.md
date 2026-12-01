# debug-053: The calculator shows 23 instead of 5

Category: Type conversion · Lesson: 53 Reading and changing content

## Problem

Adding 2 and 3 in the quick calculator shows 23.

## Reproduce

1. Press **Run Code**.
2. Log `typeof a.value`.
3. Check what + does with two strings.

**Expected:** Sum: 5

**Actual:** Sum: 23

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
