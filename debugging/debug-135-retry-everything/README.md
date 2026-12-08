# debug-135: A bad request is retried three times

Category: Resilience · Lesson: 135 Error boundaries and failure recovery

## Problem

Sending an invalid order is retried three times and takes far longer to fail than it should. Invalid input will never succeed.

## Reproduce

1. Press **Run Code**.
2. Count the attempts for the invalid order.
3. Look at which errors the retry loop treats as retryable.

**Expected:** attempts: 1
failed: 400

**Actual:** attempts: 3
failed: 400

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
