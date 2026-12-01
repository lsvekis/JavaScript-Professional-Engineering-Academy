# debug-031: The basket total stays at zero

Category: Scope error · Lesson: 31 forEach and iteration

## Problem

The basket has three items worth $18, but the total shown is 0.

## Reproduce

1. Press **Run Code**.
2. Log total inside the callback.
3. Find where total is declared.

**Expected:** Total: 18

**Actual:** Total: 0

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
