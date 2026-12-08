# debug-004: The cart log shows [object Object]

Category: Unreadable output · Lesson: 4 Using the console and understanding output

## Problem

A developer logs the cart to check its contents, but the console only shows `Cart: [object Object]`, which hides the data needed to debug.

## Reproduce

1. Press **Run Code**.
2. Compare the first line with the second line: why does one show data and the other not?

**Expected:** Cart: {items: 3, total: 135} on the first line, then Total: 135.

**Actual:** Cart: [object Object]

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
