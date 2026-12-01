# debug-072: Every chip turns selected

Category: Component props · Lesson: 72 Reusable UI components

## Problem

Selecting one filter chip marks all chips as selected, including ones created later.

## Reproduce

1. Press **Run Code**.
2. Log each chip's options object.
3. Ask whether the chips share anything.

**Expected:** true false

**Actual:** true true

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
