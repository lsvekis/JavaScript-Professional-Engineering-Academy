# debug-105: The build runs even when tests fail

Category: npm · Lesson: 105 npm, package.json and project dependencies

## Problem

The release script should stop when tests fail, but it builds and deploys anyway. The simulator models how shells run commands joined with ; and &&.

## Reproduce

1. Press **Run Code**.
2. Check the exit code of the test step.
3. Compare ; and && in the script.

**Expected:** ran: test
stopped: test failed

**Actual:** ran: test, build, deploy

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
