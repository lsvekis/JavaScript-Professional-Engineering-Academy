# debug-110: The --json output cannot be parsed

Category: CLI · Lesson: 110 Building command-line applications

## Problem

Another script runs `report --json` and parses the output, but JSON.parse fails.

## Reproduce

1. Press **Run Code**.
2. Look at every line written to stdout.
3. Find what is not JSON.

**Expected:** parsed 2 rows

**Actual:** SyntaxError: Unexpected token

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
