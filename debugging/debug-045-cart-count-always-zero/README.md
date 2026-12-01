# debug-045: Cart quantities are always undefined

Category: Map API · Lesson: 45 Sets, Maps and modern collection patterns

## Problem

The cart stores quantities in a Map, but the summary shows "Mug: undefined" after adding two mugs.

## Reproduce

1. Press **Run Code**.
2. Log the cart Map itself.
3. Compare how values are written and how they are read.

**Expected:** Mug: 2

**Actual:** Mug: undefined

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
