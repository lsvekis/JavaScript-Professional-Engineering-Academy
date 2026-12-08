# debug-123: A read-only key can delete orders

Category: Security · Lesson: 123 Secrets, permissions and dependency security

## Problem

The dashboard's key has the scope orders:read, but it was allowed to call orders:delete.

## Reproduce

1. Press **Run Code**.
2. Check the decision for each scope.
3. Look at how scopes are matched.

**Expected:** orders:read -> allowed
orders:delete -> denied

**Actual:** orders:read -> allowed
orders:delete -> allowed

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
