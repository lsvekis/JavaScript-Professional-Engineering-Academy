# debug-092: The discount rule cannot be reused

Category: Architecture · Lesson: 92 Organizing multi-file applications

## Problem

A discount function works on the page but fails in the reporting script, which has no page. It should be a reusable logic function.

## Reproduce

1. Press **Run Code**.
2. Read the error.
3. Find where the function gets its input from.

**Expected:** report: 90, 45

**Actual:** ReferenceError: document is not defined

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
