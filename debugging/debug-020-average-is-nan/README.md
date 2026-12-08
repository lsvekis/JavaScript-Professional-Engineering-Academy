# debug-020: The average shows NaN for a new user

Category: Edge case · Lesson: 20 Solving problems with iteration

## Problem

A new user with no workouts sees `Average: NaN minutes` on their dashboard.

## Reproduce

1. Press **Run Code** with an empty list.
2. Log sum and the length.
3. Work out what 0 / 0 is.

**Expected:** Average: 0 minutes

**Actual:** Average: NaN minutes

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
