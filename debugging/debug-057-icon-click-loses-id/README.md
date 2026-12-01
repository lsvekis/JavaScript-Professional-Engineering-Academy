# debug-057: Clicking the icon deletes nothing

Category: event.target · Lesson: 57 Event objects

## Problem

Clicking the trash icon inside the Delete button should delete item 42, but it logs "Deleting undefined". Clicking the button's text works.

## Reproduce

1. Press **Run Code**.
2. Log event.target inside the handler.
3. Compare target with currentTarget when the span is clicked.

**Expected:** Deleting 42

**Actual:** Deleting undefined

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
