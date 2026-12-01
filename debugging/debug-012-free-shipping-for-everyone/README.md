# debug-012: Out-of-stock items ship free

Category: Logic error · Lesson: 12 Logical operators

## Problem

Free shipping should apply only to in-stock items for members or orders of $50 or more. A member's out-of-stock order is getting free shipping.

## Reproduce

1. Press **Run Code**.
2. Read the rule in the comment and the expression below it.
3. Work out which operator JavaScript applies first.

**Expected:** Free shipping: false

**Actual:** Free shipping: true

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
