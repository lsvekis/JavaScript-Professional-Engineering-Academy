# debug-127: And steps are treated as Given

Category: Planning · Lesson: 127 Defining acceptance criteria

## Problem

A scenario's And line after Then should be another outcome check, but the parser labels it as Given.

## Reproduce

1. Press **Run Code**.
2. Look at the kind assigned to the And line.
3. Follow how the parser handles And.

**Expected:** Given: a full class
When: I join
Then: I am number 1
Then: I get an email

**Actual:** … Given: I get an email

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
