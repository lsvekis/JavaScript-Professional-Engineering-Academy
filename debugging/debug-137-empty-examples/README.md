# debug-137: The examples section is always empty

Category: AI-assisted development · Lesson: 137 Creating precise development prompts

## Problem

The prompt builder should list each example on its own line, but the Examples section is printed empty.

## Reproduce

1. Press **Run Code**.
2. Look at the lines after Examples:.
3. Check what map returns.

**Expected:** Examples:
- 2,3 -> 5
- -1,1 -> 0

**Actual:** Examples:


## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
