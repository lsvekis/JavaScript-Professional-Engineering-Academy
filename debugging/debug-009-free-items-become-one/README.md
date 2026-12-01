# debug-009: Free samples turn into one item

Category: Logic error · Lesson: 9 Booleans, null and undefined

## Problem

A sample order has a quantity of 0 (the customer removed it). The packing list should say `Quantity: 0`, but it shows `Quantity: 1`.

## Reproduce

1. Press **Run Code**.
2. Log `quantity` before the default is applied.
3. Ask which values the default operator replaces.

**Expected:** Quantity: 0

**Actual:** Quantity: 1

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
