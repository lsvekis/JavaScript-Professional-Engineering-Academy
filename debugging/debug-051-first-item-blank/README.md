# debug-051: The first item shows a blank label

Category: Text nodes · Lesson: 51 Understanding the DOM tree

## Problem

The shopping widget should say "First: Milk", but it shows "First: " with nothing after it.

## Reproduce

1. Press **Run Code**.
2. Log `list.childNodes` and look at the first node.
3. Compare childNodes with children.

**Expected:** First: Milk

**Actual:** First: 

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
