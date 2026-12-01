# debug-044: Free shipping gets charged

Category: Fallback · Lesson: 44 Nullish coalescing and default values

## Problem

Some products have a shipping cost of 0, but checkout charges the standard 4.99 for them.

## Reproduce

1. Press **Run Code**.
2. Check the shipping value for the ebook.
3. Look at how the fallback is written.

**Expected:** Ebook shipping: 0

**Actual:** Ebook shipping: 4.99

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
