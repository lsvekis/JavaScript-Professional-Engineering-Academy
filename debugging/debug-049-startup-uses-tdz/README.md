# debug-049: The page fails after moving start-up code

Category: Temporal dead zone · Lesson: 49 Hoisting and the temporal dead zone

## Problem

After moving start() to the top of the file, loading fails with "Cannot access 'TITLE' before initialization".

## Reproduce

1. Press **Run Code**.
2. Read the error.
3. Find when start() runs compared with the const line.

**Expected:** Welcome to Shop

**Actual:** ReferenceError: Cannot access 'TITLE' before initialization

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
