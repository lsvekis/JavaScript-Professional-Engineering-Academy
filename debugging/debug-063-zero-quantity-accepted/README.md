# debug-063: A quantity of 0 is accepted

Category: Constraints · Lesson: 63 Native browser validation

## Problem

The order form should refuse a quantity of 0, but the order is placed.

## Reproduce

1. Press **Run Code**.
2. Log form.noValidate and form.checkValidity().
3. Ask what turned validation off.

**Expected:** blocked

**Actual:** ordered 0

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
