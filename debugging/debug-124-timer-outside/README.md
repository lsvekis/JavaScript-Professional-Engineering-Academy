# debug-124: The measurement includes the wrong work

Category: Performance · Lesson: 124 Measuring JavaScript performance

## Problem

The report says sorting takes as long as generating the data, because the timer starts before the data is built. Only the sort should be measured.

## Reproduce

1. Press **Run Code**.
2. See which work happens between the two timestamps.
3. Move the start of the measurement.

**Expected:** sorted 20000 items
measured only the sort: true

**Actual:** measured only the sort: false

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
