# debug-112: Page 1 skips the first products

Category: API design · Lesson: 112 REST API design

## Problem

GET /products?page=1&limit=2 should return products 1 and 2, but returns 3 and 4.

## Reproduce

1. Press **Run Code**.
2. Compare page 1 with the full list.
3. Check how the start index is calculated.

**Expected:** page 1: 1,2
page 2: 3,4

**Actual:** page 1: 3,4
page 2: 5

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
