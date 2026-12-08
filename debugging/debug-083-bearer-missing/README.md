# debug-083: Always "Sign in required"

Category: Request headers · Lesson: 83 Query parameters and request headers

## Problem

The account page sends the practice token but the API keeps answering 401 Sign in required.

## Reproduce

1. Press **Run Code**.
2. Send the same headers to /echo and look at what arrives.
3. Compare the Authorization value with the format the API expects.

**Expected:** Plan: Pro

**Actual:** 401 Sign in required...

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
