# debug-067: A product name breaks the page

Category: Safe rendering · Lesson: 67 Rendering interfaces from state

## Problem

A product called "<b>Bold</b> lamp" shows as a bold word, and a name containing an img tag adds an image to the page.

## Reproduce

1. Press **Run Code**.
2. Count the b and img elements inside the list.
3. Ask how the names are inserted.

**Expected:** 0 elements from names

**Actual:** 2 elements from names

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
