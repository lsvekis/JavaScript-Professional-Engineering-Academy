# debug-040: Renamed products still show old names in orders

Category: Duplicated data · Lesson: 40 Modeling real-world information

## Problem

The "Mug" product was renamed "Travel Mug", but order history still shows "Mug".

## Reproduce

1. Press **Run Code**.
2. Compare the product's name with the name inside the order line.
3. Check where each screen reads the name from.

**Expected:** Travel Mug x2

**Actual:** Mug x2

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
