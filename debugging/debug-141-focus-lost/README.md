# debug-141: Focus is lost when the dialog closes

Category: Accessibility · Lesson: 141 Accessibility engineering

## Problem

After the dialog closes, keyboard users have to tab from the top of the page again. Focus should return to the Edit booking button.

## Reproduce

1. Press **Run Code**.
2. Check document.activeElement after closing.
3. Find where close() leaves focus.

**Expected:** focus in dialog: close
focus after close: open

**Actual:** focus after close: (body)

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
