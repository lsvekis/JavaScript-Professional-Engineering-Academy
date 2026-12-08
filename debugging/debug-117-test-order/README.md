# debug-117: Test results depend on order

Category: Integration testing · Lesson: 117 Integration testing

## Problem

The "lists one product" test passes only if it runs first. Moved after the create test, it fails.

## Reproduce

1. Press **Run Code**.
2. Read which test fails and its numbers.
3. Find where the app and its data are created.

**Expected:** ✓ creates a product
✓ lists one product
2 passed, 0 failed

**Actual:** ✗ lists one product -> Expected 2 to equal 1

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
