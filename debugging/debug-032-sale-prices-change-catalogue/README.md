# debug-032: Showing sale prices changes the catalogue

Category: Mutation bug · Lesson: 32 map and transformations

## Problem

After showing a 50% sale view, the normal catalogue also shows half prices.

## Reproduce

1. Press **Run Code**.
2. Log catalogue[0].price after the sale view is built.
3. Look at what the map callback does to each object.

**Expected:** Sale: 10 / Normal: 20

**Actual:** Sale: 10 / Normal: 10

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
