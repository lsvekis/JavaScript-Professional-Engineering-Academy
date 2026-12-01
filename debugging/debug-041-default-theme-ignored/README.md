# debug-041: The default theme never applies

Category: Defaults · Lesson: 41 Destructuring

## Problem

Users without a saved theme should get "light", but the app shows "Theme: null".

## Reproduce

1. Press **Run Code**.
2. Log the saved settings object.
3. Check which values trigger a destructuring default.

**Expected:** Theme: light

**Actual:** Theme: null

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
