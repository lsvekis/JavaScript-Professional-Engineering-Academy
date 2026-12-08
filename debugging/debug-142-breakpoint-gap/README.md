# debug-142: Tablets get no layout

Category: Responsive design · Lesson: 142 Responsive application interfaces

## Problem

Some widths get no layout at all, and the page falls back to an unstyled state. It happens around common tablet widths.

## Reproduce

1. Press **Run Code**.
2. Look at which widths return undefined.
3. Compare the end of one range with the start of the next.

**Expected:** 599 phone
600 tablet
767 tablet
768 tablet
1023 tablet
1024 desktop

**Actual:** 767 undefined …

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
