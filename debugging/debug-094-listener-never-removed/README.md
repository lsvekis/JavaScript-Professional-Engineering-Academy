# debug-094: Closed panels still update

Category: Patterns · Lesson: 94 Design patterns and reusable services

## Problem

A panel subscribes to store changes when it opens and should stop when it closes. After opening and closing it twice, each change is handled three times.

## Reproduce

1. Press **Run Code**.
2. Count the update lines for the final change.
3. Check what close() does with the subscription.

**Expected:** panel updated: 3
listeners: 1

**Actual:** panel updated: 3 (three times)
listeners: 3

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
