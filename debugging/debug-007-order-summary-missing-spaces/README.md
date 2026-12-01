# debug-007: The order summary runs words together

Category: Formatting error · Lesson: 7 Strings and template literals

## Problem

The checkout summary should read `Ada ordered 3 items for 45 dollars`. Customers see `Adaordered3itemsfor45dollars`.

## Reproduce

1. Press **Run Code** and read the summary line.
2. Compare it word by word with the expected sentence.
3. Look at what sits between each pair of + signs.

**Expected:** Ada ordered 3 items for 45 dollars

**Actual:** Adaordered3itemsfor45dollars

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
