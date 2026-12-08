# debug-125: Closed widgets keep updating

Category: Performance · Lesson: 125 Profiling, optimization and memory management

## Problem

Each widget starts a timer when opened. After opening and closing three widgets, all three timers are still running.

## Reproduce

1. Press **Run Code**.
2. Count the active timers after closing.
3. Look at what close() does.

**Expected:** active timers after close: 0

**Actual:** active timers after close: 3

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
