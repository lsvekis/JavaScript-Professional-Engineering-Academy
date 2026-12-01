# debug-055: The Save button never re-enables

Category: Boolean attributes · Lesson: 55 Updating styles, attributes and classes

## Problem

After the form becomes valid, the Save button should be enabled, but it stays greyed out.

## Reproduce

1. Press **Run Code**.
2. Log `save.disabled` and `save.getAttribute("disabled")`.
3. Read how boolean attributes work.

**Expected:** Disabled: false

**Actual:** Disabled: true

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
