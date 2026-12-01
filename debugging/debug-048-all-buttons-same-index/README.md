# debug-048: Every tab opens the last panel

Category: Closures · Lesson: 48 Closures

## Problem

Three tab handlers are created in a loop. Clicking the first tab should open panel 0, but every handler opens panel 3, which does not exist.

## Reproduce

1. Press **Run Code**.
2. Run each handler and compare the panel numbers.
3. Check how the loop variable is declared.

**Expected:** open 0, open 1, open 2

**Actual:** open 3, open 3, open 3

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
