# debug-149: The secrets file is still published

Category: Publishing · Lesson: 149 Documenting and publishing the project

## Problem

config/.env is listed in .gitignore, but the pre-publish check says it would be committed.

## Reproduce

1. Press **Run Code**.
2. Print the ignore patterns and the file path.
3. Check how they are compared.

**Expected:** config/.env ignored
src/app.js published

**Actual:** config/.env published

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
