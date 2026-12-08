# debug-100: Each reopen counts clicks twice

Category: Browser apps · Lesson: 100 Advanced browser application development

## Problem

A panel adds a click listener every time it opens. After opening it three times, one click is counted three times.

## Reproduce

1. Press **Run Code**.
2. Count the listeners after reopening.
3. Check what close() removes.

**Expected:** likes after one click: 1

**Actual:** likes after one click: 3

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
