# debug-116: Tests pass alone but fail together

Category: Unit testing · Lesson: 116 Unit testing

## Problem

Each test passes when run by itself, but run together the second one fails.

## Reproduce

1. Press **Run Code**.
2. Read the failing test's message.
3. Look for state shared between tests.

**Expected:** ✓ adds an item
✓ starts empty
2 passed, 0 failed

**Actual:** ✗ starts empty -> Expected 1 to equal 0

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
