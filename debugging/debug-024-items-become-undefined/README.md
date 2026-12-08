# debug-024: New cart items are undefined

Category: Syntax trap · Lesson: 24 Arrow functions

## Problem

A helper that creates cart items returns undefined, so the cart shows `Item: undefined`.

## Reproduce

1. Press **Run Code**.
2. Log the value returned by createItem.
3. Look closely at the braces after =>.

**Expected:** Item: Mug

**Actual:** Item: undefined

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
