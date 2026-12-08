# debug-080: The report prints before the data arrives

Category: Event loop · Lesson: 80 The event loop and task queues

## Problem

A report is printed with setTimeout(..., 0) to "wait until the data has loaded", but the data comes from the practice API and is not there yet.

## Reproduce

1. Press **Run Code**.
2. Log when the data arrives and when the report prints.
3. Ask what a 0 ms timer actually waits for.

**Expected:** Report: 3 users

**Actual:** Report: 0 users

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
