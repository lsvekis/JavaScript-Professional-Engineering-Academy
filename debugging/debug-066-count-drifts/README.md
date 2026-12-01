# debug-066: The unread count goes negative

Category: Duplicated state · Lesson: 66 Understanding application state

## Problem

Marking the same message as read twice makes the unread count go below the number of unread messages, eventually negative.

## Reproduce

1. Press **Run Code**.
2. Compare state.unread with the messages that are actually unread.
3. Ask why the two can disagree.

**Expected:** Unread: 1

**Actual:** Unread: 0

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
