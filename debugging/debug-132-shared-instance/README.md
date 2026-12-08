# debug-132: Every cart shares the same items

Category: Patterns · Lesson: 132 Strategy and factory patterns

## Problem

The cart factory should create a separate cart for each customer, but adding an item to Ada's cart also shows it in Sam's.

## Reproduce

1. Press **Run Code**.
2. Compare the two carts.
3. Check what the factory returns each time.

**Expected:** ada: Lamp
sam: Desk

**Actual:** ada: Lamp, Desk
sam: Lamp, Desk

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
