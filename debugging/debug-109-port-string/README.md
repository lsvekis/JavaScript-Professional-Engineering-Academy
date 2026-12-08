# debug-109: The server picks a strange port

Category: Configuration · Lesson: 109 Environment variables and configuration

## Problem

The admin server should listen on PORT + 1 (8081) but prints port 80801.

## Reproduce

1. Press **Run Code**.
2. Check the type of process.env.PORT.
3. Look at how the admin port is calculated.

**Expected:** admin port 8081

**Actual:** admin port 80801

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
