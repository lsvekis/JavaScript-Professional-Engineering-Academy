# debug-106: The greeting uses the wrong name

Category: Node runtime · Lesson: 106 Understanding Node.js

## Problem

Running `node greet.js Ada` should print Hello, Ada! but prints a file path instead.

## Reproduce

1. Press **Run Code**.
2. Print the whole process.argv array.
3. Count which index holds the user's word.

**Expected:** Hello, Ada!

**Actual:** Hello, /project/greet.js!

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
