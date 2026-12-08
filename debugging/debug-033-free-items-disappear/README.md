# debug-033: Free items disappear from the order

Category: Truthiness bug · Lesson: 33 filter and selection

## Problem

A promotion adds a free tote bag (price 0), but it vanishes from the order list.

## Reproduce

1. Press **Run Code**.
2. Log each price and what the predicate returns for it.
3. Think about which values are falsy.

**Expected:** Lines: Mug, Tote, Tea

**Actual:** Lines: Mug, Tea

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
