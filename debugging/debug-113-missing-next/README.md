# debug-113: Requests never reach the handler

Category: Middleware · Lesson: 113 Routing and middleware

## Problem

After adding a logging middleware, every request ends with no response.

## Reproduce

1. Press **Run Code**.
2. Check which steps ran.
3. Read the logging middleware.

**Expected:** log GET /products
200 ["lamp"]

**Actual:** log GET /products
0 (no response: res.end() was never called)

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
