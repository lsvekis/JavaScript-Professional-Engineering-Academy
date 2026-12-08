# debug-047: The helper uses the wrong exchange rate

Category: Lexical scope · Lesson: 47 Lexical environments

## Problem

The conversion for euros should use the euro rate set in convertToEuro, but the result uses the default rate of 1.

## Reproduce

1. Press **Run Code**.
2. Note which rate the helper uses.
3. Check where applyRate is written and where rate is declared.

**Expected:** 100 -> 92

**Actual:** 100 -> 100

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
