# debug-103: The secret file is still tracked

Category: Git · Lesson: 103 Git fundamentals

## Problem

A developer added .env to .gitignore, but the check still says the secrets file is tracked. The checker models Git's rule: ignore patterns only apply to untracked files.

## Reproduce

1. Press **Run Code**.
2. Look at which files are already tracked.
3. Check what the cleanup step does.

**Expected:** .env tracked: false

**Actual:** .env tracked: true

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
