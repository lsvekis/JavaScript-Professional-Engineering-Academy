# debug-074: Search shows "no results" although there are matches

Category: Pagination state · Lesson: 74 Filtering, searching and pagination

## Problem

On page 3 of all products, searching for "lamp" shows an empty list, although two lamps exist.

## Reproduce

1. Press **Run Code**.
2. Log state.page after the search.
3. Ask which page of the search results is being shown.

**Expected:** 2 shown

**Actual:** 0 shown

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
