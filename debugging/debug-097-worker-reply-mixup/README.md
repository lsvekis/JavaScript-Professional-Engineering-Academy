# debug-097: Answers arrive for the wrong question

Category: Web Workers · Lesson: 97 Web Workers

## Problem

Two calculations are sent to a worker at the same time. The slow one (a sum) should give 5050 and the fast one (a double) 42, but both promises receive the same answer.

## Reproduce

1. Press **Run Code**.
2. Compare each label with its value.
3. Check how each reply is matched to its request.

**Expected:** sum: 5050, double: 42

**Actual:** sum: 42, double: 42

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
