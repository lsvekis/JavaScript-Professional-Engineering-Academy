# debug-102: The log shows the wrong cart

Category: DevTools · Lesson: 102 Browser developer tools

## Problem

A developer logs a cart snapshot before checkout to compare later, but the saved snapshot already shows the cart after the discount, so the comparison is useless.

## Reproduce

1. Press **Run Code**.
2. Compare the before and after lines.
3. Check whether before holds a copy or the same object.

**Expected:** before: 50, after: 45

**Actual:** before: 45, after: 45

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
