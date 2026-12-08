# debug-091: The theme never changes

Category: Modules · Lesson: 91 ES module imports and exports

## Problem

A theme module exports the current theme and a toggle function. After toggling, the app still reports the old theme.

## Reproduce

1. Press **Run Code**.
2. Compare the value read before and after toggling.
3. Check where the theme value is read.

**Expected:** before: light
after: dark

**Actual:** before: light
after: light

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
