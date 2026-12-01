# debug-030: Deleting an unknown contact deletes the last one

Category: Edge case · Lesson: 30 Building collection-based applications

## Problem

A stale button tries to delete contact 7, which no longer exists, and the last contact in the list disappears.

## Reproduce

1. Press **Run Code**.
2. Log the index findIndex returns.
3. Look up what splice does with a negative start.

**Expected:** Contacts: Ada, Grace, Linus

**Actual:** Contacts: Ada, Grace

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
