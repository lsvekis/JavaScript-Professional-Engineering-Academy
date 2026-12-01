# debug-035: The clearance total includes full-price items

Category: Pipeline order · Lesson: 35 Combining array methods into processing pipelines

## Problem

The clearance report should total only items marked clearance, but it shows a total of 0.

## Reproduce

1. Press **Run Code**.
2. Log the array after the map step.
3. Check what the filter step receives.

**Expected:** Clearance total: 35

**Actual:** Clearance total: 0

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
