# debug-001: The welcome banner never appears

Category: Syntax error · Lesson: 1 What JavaScript is and where it runs

## Problem

The store's start-up script should print a welcome banner and today's special. When it runs, the console shows only a red error and neither line appears, not even the second line, which looks correct.

## Reproduce

1. Press **Run Code** without changing anything.
2. Read the error name, message and line number.
3. Notice that no lines were printed at all.

**Expected:** Two lines: Welcome to the JavaScript store, then Today's special: 3 for 2.

**Actual:** SyntaxError on line 1 and no output at all.

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
