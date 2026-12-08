# debug-101: The settings file will not load

Category: Editor tooling · Lesson: 101 Working with VS Code

## Problem

A script reads the team's settings file to check formatOnSave, but it crashes before printing anything useful.

## Reproduce

1. Press **Run Code**.
2. Read the error message and its position.
3. Look at the end of the settings text.

**Expected:** formatOnSave: true

**Actual:** SyntaxError: … JSON …

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
