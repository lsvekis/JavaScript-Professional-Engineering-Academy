# debug-054: Tasks appear twice after adding one

Category: Rendering · Lesson: 54 Creating and removing elements

## Problem

After adding "Call Sam", the list shows five items: the first two tasks appear twice.

## Reproduce

1. Press **Run Code**.
2. Count the items in the preview.
3. Follow what render() does on its second call.

**Expected:** Items shown: 3

**Actual:** Items shown: 5

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
