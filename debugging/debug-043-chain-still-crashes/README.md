# debug-043: Optional chaining in the wrong place

Category: Optional chaining · Lesson: 43 Optional chaining

## Problem

The team added ?. to stop a crash for guests, but the receipt still throws a TypeError for guest orders.

## Reproduce

1. Press **Run Code**.
2. Read the error message.
3. Work out which value is undefined and where the ?. sits.

**Expected:** Receipt for Guest

**Actual:** TypeError: Cannot read properties of undefined (reading 'name')

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
