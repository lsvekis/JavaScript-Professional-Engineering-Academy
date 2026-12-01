# debug-050: Folder size calculation overflows the stack

Category: Recursion · Lesson: 50 Understanding execution contexts

## Problem

Calculating the size of a folder tree throws RangeError: Maximum call stack size exceeded instead of returning 60.

## Reproduce

1. Press **Run Code**.
2. Read the error name.
3. Look at what totalSize calls itself with.

**Expected:** Total: 60

**Actual:** RangeError: Maximum call stack size exceeded

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
