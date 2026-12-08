# debug-133: Points vanish when a transfer fails

Category: Patterns · Lesson: 133 Repository and service layers

## Problem

A transfer to an unknown account fails as expected, but the sender has lost the points anyway.

## Reproduce

1. Press **Run Code**.
2. Compare Ada's balance before and after the failed transfer.
3. Find when the service saves.

**Expected:** Unknown account zoe
ada 100

**Actual:** Unknown account zoe
ada 70

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
