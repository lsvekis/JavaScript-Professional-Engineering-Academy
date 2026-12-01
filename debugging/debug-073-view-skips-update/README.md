# debug-073: The list never shows new items

Category: Immutability · Lesson: 73 State-driven rendering

## Problem

Dispatching add changes the state, but the list keeps showing only the first item. The view skips rendering when the items array has not changed.

## Reproduce

1. Press **Run Code**.
2. Compare the old and new items arrays with ===.
3. Ask how the reducer changes the array.

**Expected:** rendered: 2

**Actual:** rendered: 1

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
