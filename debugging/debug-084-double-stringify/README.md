# debug-084: An order needs at least one item?

Category: Request bodies · Lesson: 84 POST requests and data submission

## Problem

The checkout sends a cart with two items, but the API answers that the order has no items.

## Reproduce

1. Press **Run Code**.
2. Send the same body to /echo and print what arrives.
3. Look at the quotes in the body.

**Expected:** 201 ord-1001

**Actual:** 422 An order needs at least one item.

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
