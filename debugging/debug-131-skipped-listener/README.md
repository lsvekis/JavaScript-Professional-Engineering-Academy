# debug-131: A listener is skipped after another unsubscribes

Category: Patterns · Lesson: 131 Observer and publish-subscribe patterns

## Problem

Three listeners handle the first event. The first one unsubscribes itself as it runs, and then the second one never runs.

## Reproduce

1. Press **Run Code**.
2. Count the lines printed for the first event.
3. Look at how emit loops over the array.

**Expected:** once: first
log: first
stats: first
log: second
stats: second

**Actual:** once: first
stats: first
…

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
