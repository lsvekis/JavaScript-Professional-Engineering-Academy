# debug-088: The team grew past its limit

Category: Encapsulation · Lesson: 88 Private fields and encapsulation

## Problem

A team allows at most 3 members, but after one caller edits the members list the team has 5.

## Reproduce

1. Press **Run Code**.
2. Find the line that changes the list from outside.
3. Check what the members getter returns.

**Expected:** 3 members, add blocked: Team is full

**Actual:** 5 members, add blocked: Team is full

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
