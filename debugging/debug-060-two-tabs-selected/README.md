# debug-060: Two tabs look selected at once

Category: Component state · Lesson: 60 Building interactive components

## Problem

After clicking Week and then Month, both Week and Month are marked as selected.

## Reproduce

1. Press **Run Code**.
2. Log every tab's aria-selected after each click.
3. Ask which tabs the handler updates.

**Expected:** Day:false Week:false Month:true

**Actual:** Day:false Week:true Month:true

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
