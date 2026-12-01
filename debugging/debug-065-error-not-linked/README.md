# debug-065: The error is invisible to screen readers

Category: Accessibility · Lesson: 65 Accessible form feedback

## Problem

Sighted users see "Use digits only", but screen reader users hear nothing about the error when they return to the field.

## Reproduce

1. Press **Run Code**.
2. Log the field's aria-describedby and aria-invalid.
3. Ask how assistive technology finds the message.

**Expected:** phone-msg true Use digits only

**Actual:** null null Use digits only

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
