# debug-082: The profile says Hello, undefined

Category: fetch · Lesson: 82 Fetch and JSON

## Problem

A greeting loads user 5, which does not exist. Instead of the fallback message, the page shows "Hello, undefined" and the catch never runs.

## Reproduce

1. Press **Run Code**.
2. Log res.status before reading the body.
3. Look at what the JSON body contains for a 404.

**Expected:** Could not load user 5 (404)

**Actual:** Hello, undefined

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
