# debug-126: A must-have is missing from the plan

Category: Planning · Lesson: 126 Gathering requirements

## Problem

The release plan should list every Must requirement, but R3 is missing even though the client marked it as a must.

## Reproduce

1. Press **Run Code**.
2. Print each requirement's priority exactly.
3. Compare it with the filter.

**Expected:** release plan: R1, R3, R4

**Actual:** release plan: R1, R4

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
