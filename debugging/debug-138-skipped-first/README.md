# debug-138: The generated total is too small

Category: AI-assisted development · Lesson: 138 Reviewing and verifying AI-generated code

## Problem

An assistant wrote sum(list). The basket total is 4 less than it should be.

## Reproduce

1. Press **Run Code**.
2. Try sum([4]) on its own.
3. Read the loop's start value.

**Expected:** total: 12

**Actual:** total: 8

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
