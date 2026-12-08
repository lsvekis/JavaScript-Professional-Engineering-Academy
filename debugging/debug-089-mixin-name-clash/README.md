# debug-089: The widget forgot how to save

Category: Composition · Lesson: 89 Composition versus inheritance

## Problem

A form widget mixes in validation and saving. Saving should report the stored data, but it returns the validation result instead.

## Reproduce

1. Press **Run Code**.
2. List the method names of each mixin.
3. Check the order of Object.assign.

**Expected:** valid: true
saved: {"title":"Notes"}

**Actual:** valid: true
saved: true

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
