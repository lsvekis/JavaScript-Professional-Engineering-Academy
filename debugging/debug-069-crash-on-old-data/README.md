# debug-069: The app crashes after an update

Category: Parsing · Lesson: 69 JSON serialization

## Problem

After a new release, some people's app shows nothing. Their browsers still hold data saved by an old version, which stored the count as plain text.

## Reproduce

1. Press **Run Code**.
2. Read the error in the console.
3. Look at what is stored under the key.

**Expected:** Items: 0

**Actual:** Uncaught SyntaxError

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
