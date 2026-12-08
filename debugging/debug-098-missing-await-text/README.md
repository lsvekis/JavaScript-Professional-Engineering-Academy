# debug-098: The importer finds no rows

Category: File API · Lesson: 98 File and Blob APIs

## Problem

A CSV importer should count 2 rows in the chosen file, but it reports 0 and a strange value.

## Reproduce

1. Press **Run Code**.
2. Log typeof text.
3. Check how the file is read.

**Expected:** rows: 2

**Actual:** rows: 0 ([object Promise])

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
