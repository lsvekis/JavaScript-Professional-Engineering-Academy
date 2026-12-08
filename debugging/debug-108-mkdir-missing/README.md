# debug-108: The report cannot be saved

Category: File system · Lesson: 108 Working with files and directories

## Problem

The report script should save reports/2026/december.txt but fails with ENOENT.

## Reproduce

1. Press **Run Code**.
2. Read the error code and path.
3. Check which folders exist.

**Expected:** saved reports/2026/december.txt

**Actual:** ENOENT: no such file or directory, open 'reports/2026/december.txt'

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
