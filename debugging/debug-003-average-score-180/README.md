# debug-003: The average score is 180

Category: Incorrect calculation · Lesson: 3 Statements, expressions and comments

## Problem

A grade report should show the average of three quiz scores (70, 80 and 90). It prints 180, which is higher than any single score.

## Reproduce

1. Press **Run Code** and read the printed average.
2. Ask: can an average be larger than every score? That tells you the formula is wrong.
3. Use **Visualize** or add console.log lines to see each part.

**Expected:** Average score: 80

**Actual:** Average score: 180

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
