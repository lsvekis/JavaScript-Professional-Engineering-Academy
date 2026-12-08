# debug-076: The greeting says Hello, guest

Category: Async timing · Lesson: 76 Synchronous and asynchronous execution

## Problem

A page loads the user's name asynchronously and should greet them by name, but it always says "Hello, guest".

## Reproduce

1. Press **Run Code**.
2. Note when the greeting prints compared with when the name arrives.
3. Log inside the callback.

**Expected:** Hello, Lin

**Actual:** Hello, guest

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
