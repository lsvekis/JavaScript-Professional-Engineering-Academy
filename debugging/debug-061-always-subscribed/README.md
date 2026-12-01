# debug-061: Everyone is subscribed

Category: Checkboxes · Lesson: 61 Reading form values

## Problem

People who leave the Subscribe box empty are still added to the mailing list.

## Reproduce

1. Press **Run Code**.
2. Log subscribe.value and subscribe.checked.
3. Ask what makes the condition true.

**Expected:** kim@example.com subscribed: false

**Actual:** kim@example.com subscribed: true

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
