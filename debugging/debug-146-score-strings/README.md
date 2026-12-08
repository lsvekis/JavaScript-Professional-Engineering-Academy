# debug-146: The ranking puts the weakest idea first

Category: Portfolio · Lesson: 146 Selecting a portfolio project

## Problem

Scores were read from a form and the ranking now puts the idea with the lowest total first.

## Reproduce

1. Press **Run Code**.
2. Print each total.
3. Check the types of the scores.

**Expected:** Clinic booking 12
Budget tracker 9
Notes app 6

**Actual:** Notes app 222 …

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
