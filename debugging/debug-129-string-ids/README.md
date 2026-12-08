# debug-129: Bookings cannot find their member

Category: Data modeling · Lesson: 129 Modeling application data

## Problem

Every booking shows Unknown member even though the member exists.

## Reproduce

1. Press **Run Code**.
2. Print typeof for both ids.
3. Compare how they are matched.

**Expected:** Ada -> Yoga
Sam -> Yoga

**Actual:** Unknown member -> Yoga (twice)

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
