# debug-140: Every AI label comes back undefined

Category: AI integration · Lesson: 140 Integrating AI into JavaScript applications

## Problem

The feedback labeller prints undefined for every message. The practice endpoint is up and the prompt looks correct.

## Reproduce

1. Press **Run Code**.
2. Print res.status and the response body.
3. Compare the Authorization header with the API's documentation.

**Expected:** status 200
label: positive

**Actual:** status 401
label: undefined

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
