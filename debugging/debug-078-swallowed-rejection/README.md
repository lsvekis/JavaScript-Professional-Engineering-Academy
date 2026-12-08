# debug-078: A failed save reports success

Category: Promises · Lesson: 78 Promises

## Problem

Saving a document fails on the server, but the page still says "Saved!" and the error disappears.

## Reproduce

1. Press **Run Code**.
2. Add a catch that logs the error.
3. Find the step that does not pass the save's promise along.

**Expected:** Save failed: Disk quota exceeded

**Actual:** Saved!

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
