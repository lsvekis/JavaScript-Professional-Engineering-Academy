# debug-090: The second report is empty

Category: Iterators · Lesson: 90 Iterators, generators and iterable objects

## Problem

Two reports should both list the orders, but the second report always prints nothing.

## Reproduce

1. Press **Run Code**.
2. Count the lines in each report.
3. Check what orders holds and how many times it can be read.

**Expected:** count: 3
total: 60

**Actual:** count: 3
total: 0

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
