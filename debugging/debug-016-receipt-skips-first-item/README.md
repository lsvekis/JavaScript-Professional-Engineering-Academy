# debug-016: The receipt skips the first item

Category: Off-by-one error · Lesson: 16 For loops

## Problem

A three-item receipt only shows two items and the total is too low.

## Reproduce

1. Press **Run Code**.
2. Count the item lines.
3. Log i at the start of each iteration.

**Expected:** Total: $9

**Actual:** Total: $7

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
