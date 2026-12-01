# debug-021: The footer appears before the items

Category: Logic error · Lesson: 21 Function declarations and expressions

## Problem

Receipts show the thank-you footer at the top instead of after the items.

## Reproduce

1. Press **Run Code**.
2. Find where printFooter is called.
3. Compare with the order the lines should appear.

**Expected:** Tea / Cake / Thank you!

**Actual:** Thank you! / Tea / Cake

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
