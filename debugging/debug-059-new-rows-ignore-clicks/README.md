# debug-059: New rows ignore clicks

Category: Delegation · Lesson: 59 Event delegation

## Problem

Rows that exist when the page loads can be selected. Rows added with the Add button cannot.

## Reproduce

1. Press **Run Code**.
2. Count the selected rows after clicking the new one.
3. Ask when the listeners were attached and to which elements.

**Expected:** selected: Row 2

**Actual:** selected: none

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
