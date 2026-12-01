# debug-042: Undo history changes when the draft changes

Category: Shallow copy · Lesson: 42 Spread and rest syntax

## Problem

The editor saves a snapshot before editing, but the snapshot changes too, so undo shows the edited tags.

## Reproduce

1. Press **Run Code**.
2. Compare snapshot.tags with draft.tags.
3. Check whether they are the same array.

**Expected:** Snapshot tags: draft

**Actual:** Snapshot tags: draft,urgent

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
