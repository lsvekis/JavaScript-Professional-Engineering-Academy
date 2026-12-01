# debug-014: Silver members get two discounts

Category: Logic error · Lesson: 14 Switch statements and conditional expressions

## Problem

Silver members should get 10% off. The checkout applies 10% and then another 5%, and the final price is too low.

## Reproduce

1. Press **Run Code**.
2. Count how many discount lines run for a silver member.
3. Look at the end of each case.

**Expected:** Price: 90

**Actual:** Price: 85.5

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
