# debug-148: A failing async test reports as passed

Category: Testing · Lesson: 148 Testing and reviewing the implementation

## Problem

The test for loading a profile is reported as passed, but the function returns the wrong name. The failure appears later as an unhandled error.

## Reproduce

1. Press **Run Code**.
2. Look at when the assertion runs.
3. Check whether the runner waits for the test.

**Expected:** ✗ loads profile: got Sam

**Actual:** ✓ loads profile

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
