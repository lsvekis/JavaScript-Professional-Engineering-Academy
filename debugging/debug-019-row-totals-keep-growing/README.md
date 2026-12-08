# debug-019: Each store's total includes the stores before it

Category: State error · Lesson: 19 Nested loops and patterns

## Problem

The weekly report shows the right total for Store 1, but every later store is far too high.

## Reproduce

1. Press **Run Code**.
2. Add Store 2's numbers by hand.
3. Check where rowTotal starts for each row.

**Expected:** Store 1: 10 / Store 2: 6

**Actual:** Store 1: 10 / Store 2: 16

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
