# debug-150: One roadmap idea scores Infinity

Category: Planning · Lesson: 150 Presenting and extending the finished application

## Problem

The roadmap ranks 'Fix typo' above everything with a score of Infinity.

## Reproduce

1. Press **Run Code**.
2. Print each idea's effort.
3. Check what dividing by zero gives.

**Expected:** Error: Fix typo: effort must be greater than 0

**Actual:** Infinity Fix typo

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
