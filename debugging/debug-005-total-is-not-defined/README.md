# debug-005: total is not defined

Category: Reference error · Lesson: 5 Reading errors and developing a programming mindset

## Problem

An order summary prints the item count and then crashes with `ReferenceError: total is not defined`, even though the developer is sure they created the total.

## Reproduce

1. Press **Run Code**.
2. Note which line ran before the error and which line failed.
3. Compare the failing name with every name declared above it.

**Expected:** Items: 6, then Total: 135

**Actual:** Items: 6, then ReferenceError: total is not defined

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
