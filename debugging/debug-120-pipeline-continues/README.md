# debug-120: The pipeline deploys after failing tests

Category: CI · Lesson: 120 Regression testing and continuous integration

## Problem

The CI script should stop when tests fail, but it carries on and deploys.

## Reproduce

1. Press **Run Code**.
2. Check the result of the test step.
3. See how the loop handles failures.

**Expected:** lint ok
test FAILED
stopped before deploy

**Actual:** lint ok, test FAILED, deploy ok

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
