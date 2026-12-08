# debug-070: The count is always one behind

Category: Asynchronous requests · Lesson: 70 IndexedDB fundamentals

## Problem

After saving a task, the app shows the number of tasks, but the number never includes the task that was just saved.

## Reproduce

1. Press **Run Code**.
2. Log when the put finishes and when the count is read.
3. Ask which request runs first.

**Expected:** Tasks: 1

**Actual:** Tasks: 0

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
