# debug-027: Showing a preview empties the cart

Category: Mutation bug · Lesson: 27 Adding and removing elements

## Problem

After the cart preview shows the first two items, the cart total only counts the last item.

## Reproduce

1. Press **Run Code**.
2. Log cart before and after the preview line.
3. Check which method the preview uses.

**Expected:** Preview: Tea, Mug / Items in cart: 3

**Actual:** Preview: Tea, Mug / Items in cart: 1

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
