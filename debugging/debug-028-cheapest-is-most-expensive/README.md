# debug-028: "Cheapest first" shows the most expensive item

Category: Logic error · Lesson: 28 Searching and sorting arrays

## Problem

Prices of 8, 75 and 120 are sorted "cheapest first", but the first card shows $120.

## Reproduce

1. Press **Run Code**.
2. Log the sorted prices.
3. Look at what sort() compares by default.

**Expected:** Cheapest: $8

**Actual:** Cheapest: $120

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
