# debug-130: The schedule starts tasks too early

Category: Planning · Lesson: 130 Planning implementation milestones

## Problem

The schedule says the UI can start on day 2, but it depends on the API, which only finishes on day 5.

## Reproduce

1. Press **Run Code**.
2. Check the start of ui against the finish of api.
3. Look at the order tasks are processed in.

**Expected:** db 0-1
api 1-5
ui 5-8

**Actual:** ui starts before api finishes

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
