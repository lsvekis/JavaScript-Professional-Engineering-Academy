# debug-104: Payments changes skip the payments team

Category: GitHub · Lesson: 104 GitHub repositories and collaboration

## Problem

Changes to payment files should be reviewed by @payments, but the owners check assigns @frontend.

## Reproduce

1. Press **Run Code**.
2. Find the rules that match web/payments/card.js.
3. Remember that the last matching rule wins.

**Expected:** web/payments/card.js -> @payments

**Actual:** web/payments/card.js -> @frontend

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
