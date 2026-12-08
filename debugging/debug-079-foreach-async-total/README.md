# debug-079: The cart total is $0.00

Category: Async loops · Lesson: 79 Async and await

## Problem

A cart page fetches each product's price and adds them up, but the total always prints as $0.00.

## Reproduce

1. Press **Run Code**.
2. Log inside the callback to see when each price arrives.
3. Compare the time of the total with the time of the prices.

**Expected:** Total: $43.24

**Actual:** Total: $0.00

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
