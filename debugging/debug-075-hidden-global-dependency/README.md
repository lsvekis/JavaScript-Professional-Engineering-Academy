# debug-075: The second widget shows the first widget's data

Category: Dependencies · Lesson: 75 Building maintainable browser applications

## Problem

Two favourite-list widgets should each save their own data. Adding to the second widget changes what the first one shows.

## Reproduce

1. Press **Run Code**.
2. Look at the storage keys that are written.
3. Ask which key each widget uses.

**Expected:** w1: Tea | w2: Mug

**Actual:** w1: Tea, Mug | w2: Tea, Mug

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
