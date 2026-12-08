# debug-099: The product stays "not found" forever

Category: Offline · Lesson: 99 Service workers and offline applications

## Problem

A product page briefly returned an error. Later the server works again, but the page keeps showing the error, because the error was cached.

## Reproduce

1. Press **Run Code**.
2. Check which responses were stored in the cache.
3. Look at when cache.put is called.

**Expected:** first: error 404
second: Notebook

**Actual:** first: error 404
second: error 404

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
