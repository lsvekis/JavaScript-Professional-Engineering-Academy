# debug-144: Users flip between old and new checkout

Category: Deployment · Lesson: 144 Deployment and continuous integration

## Problem

The new checkout is rolled out to 30% of users, but the same user sees the new and the old checkout on different page loads.

## Reproduce

1. Press **Run Code**.
2. Check the same user five times.
3. Look at how the flag decides.

**Expected:** user-7: same answer every time

**Actual:** user-7: answers differ

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
