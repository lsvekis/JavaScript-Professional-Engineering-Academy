# debug-064: Matching passwords still show an error

Category: Cross-field validation · Lesson: 64 Custom validation rules

## Problem

If the confirm box is typed first and then the password is corrected to match, the form still says the passwords do not match.

## Reproduce

1. Press **Run Code**.
2. Log confirm.validationMessage after each step.
3. Ask which field changes trigger the check.

**Expected:** valid: true

**Actual:** valid: false

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
