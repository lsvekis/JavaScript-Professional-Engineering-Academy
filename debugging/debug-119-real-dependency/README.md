# debug-119: The test sends a real request

Category: Mocking · Lesson: 119 Mocking and test fixtures

## Problem

The test for notifyUser should use the mock sender, but the mock is never called and the code tries the real service.

## Reproduce

1. Press **Run Code**.
2. Check the mock's callCount.
3. See which sender notifyUser actually uses.

**Expected:** ✓ notifies the user once
1 passed, 0 failed

**Actual:** ✗ notifies the user once -> Expected 0 to equal 1

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
