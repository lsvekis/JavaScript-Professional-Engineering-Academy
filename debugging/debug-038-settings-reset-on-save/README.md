# debug-038: Changing the theme deletes the alert settings

Category: Overwrite bug · Lesson: 38 Nested objects and arrays

## Problem

After switching to dark mode, the user's alert preferences are gone.

## Reproduce

1. Press **Run Code**.
2. Log settings.prefs before and after the change.
3. Look at what is assigned to prefs.

**Expected:** dark true

**Actual:** dark undefined

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
