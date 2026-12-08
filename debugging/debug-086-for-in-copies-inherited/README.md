# debug-086: The saved settings contain defaults

Category: Prototypes · Lesson: 86 Prototypes and inheritance

## Problem

Only the settings a user changed should be saved, but the saved object also contains every default.

## Reproduce

1. Press **Run Code**.
2. Compare the saved object with the user's own changes.
3. Check how the keys are collected.

**Expected:** {fontSize: 18}

**Actual:** {fontSize: 18, theme: "light", language: "en"}

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
