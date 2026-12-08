# debug-085: A missing product takes forever to report

Category: Retries · Lesson: 85 Network failures, cancellation and retries

## Problem

Loading a product that does not exist should fail quickly with "HTTP 404". Instead the client retries again and again before giving up with a vague message.

## Reproduce

1. Press **Run Code**.
2. Count the attempts it makes.
3. Ask which statuses can ever succeed on a retry.

**Expected:** attempts: 1, error: HTTP 404

**Actual:** attempts: 4, error: Gave up

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
