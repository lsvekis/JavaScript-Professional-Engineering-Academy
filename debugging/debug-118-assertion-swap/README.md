# debug-118: The failure message is back to front

Category: Testing · Lesson: 118 Test-driven development

## Problem

A failing test says "Expected 15 to equal 12" although the function returned 12, which confused the team for an hour. The function is also wrong for the boundary case.

## Reproduce

1. Press **Run Code**.
2. Compare the message with what the function returned.
3. Check the argument order and the boundary.

**Expected:** ✓ 10% off orders of 100 or more
1 passed, 0 failed

**Actual:** ✗ … Expected 15 to equal 12

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
