# debug-111: The server logs an error after a 404

Category: HTTP server · Lesson: 111 Creating HTTP servers

## Problem

Requests for unknown users get a 404, but the server then logs an error, and in real Node it would crash with ERR_STREAM_WRITE_AFTER_END.

## Reproduce

1. Press **Run Code**.
2. Read the log after the 404 line.
3. Trace what runs after the first res.end.

**Expected:** 404 {"error":"No such user"}
handler finished cleanly

**Actual:** 404 … then: Error: write after end

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
