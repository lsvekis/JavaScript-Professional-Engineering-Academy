# debug-107: The log message repeats more each time

Category: Node runtime · Lesson: 107 Node.js modules and runtime behavior

## Problem

Each job should log `saved` once, but the third job logs it three times.

## Reproduce

1. Press **Run Code**.
2. Count the saved lines for each job.
3. Find where the listener is added.

**Expected:** job 1 saved
job 2 saved
job 3 saved

**Actual:** job 1 saved, job 2 saved twice, job 3 saved three times

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
