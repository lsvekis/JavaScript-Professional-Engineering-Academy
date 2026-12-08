# debug-087: The timer never counts

Category: Classes · Lesson: 87 Classes and constructors

## Problem

A stopwatch class should count three ticks, but the count stays at 0 and an error appears.

## Reproduce

1. Press **Run Code**.
2. Read the error message.
3. Look at how tick is passed to setTimeout.

**Expected:** ticks: 3

**Actual:** Uncaught TypeError … then ticks: 0

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
