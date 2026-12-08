# debug-128: Users book past the limit

Category: Architecture · Lesson: 128 Designing application architecture

## Problem

The booking limit (2 per day) is checked in the page, but a script that calls the API directly booked 5 classes.

## Reproduce

1. Press **Run Code**.
2. See which path the script uses.
3. Find where the limit is checked.

**Expected:** page: limit reached
api: limit reached

**Actual:** page: limit reached
api: booked 3

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
