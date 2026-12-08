# debug-095: The refactor changed the original data

Category: Refactoring · Lesson: 95 Refactoring and separation of concerns

## Problem

A sorting step was extracted into its own function during a refactor. Now the original list order is lost, and the "as entered" view shows the sorted order.

## Reproduce

1. Press **Run Code**.
2. Compare the two lines.
3. Check whether the extracted function changes its input.

**Expected:** as entered: Pens, Lamp, Mug
by price: Pens, Mug, Lamp

**Actual:** as entered: Pens, Mug, Lamp
by price: Pens, Mug, Lamp

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
