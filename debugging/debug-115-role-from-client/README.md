# debug-115: Anyone can open the admin page

Category: Authentication · Lesson: 115 Authentication and authorization concepts

## Problem

A tester sent a request with the header X-Role: admin and got into the admin page without being an admin.

## Reproduce

1. Press **Run Code**.
2. Look at where the role comes from.
3. Compare it with the user stored on the server.

**Expected:** sam -> 403
ada -> 200

**Actual:** sam -> 200
ada -> 200

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
