# debug-029: Removing expired coupons skips some

Category: Mutation during iteration · Lesson: 29 Iterating over collections

## Problem

Two expired coupons are next to each other, and only one of them is removed.

## Reproduce

1. Press **Run Code**.
2. Log i and coupons[i] at the start of each pass.
3. Watch what happens after splice.

**Expected:** Active: SAVE5, FREESHIP

**Actual:** Active: SAVE5, OLD2, FREESHIP

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
