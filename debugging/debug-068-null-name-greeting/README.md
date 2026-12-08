# debug-068: First-time visitors are greeted as null

Category: Missing values · Lesson: 68 Local storage and session storage

## Problem

Returning visitors see "Welcome back, Ada", but new visitors see "Welcome back, null".

## Reproduce

1. Press **Run Code** (storage starts empty, like a new visitor).
2. Log what getItem returns.
3. Ask what should happen when nothing is saved.

**Expected:** Welcome!

**Actual:** Welcome back, null

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
