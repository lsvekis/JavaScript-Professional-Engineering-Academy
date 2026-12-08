# debug-046: The counter shows 1 every time

Category: Scope · Lesson: 46 Global, function and block scope

## Problem

A like button should count up, but after three clicks the counter still shows 1.

## Reproduce

1. Press **Run Code**.
2. Notice the counter after three clicks.
3. Find where count is declared.

**Expected:** Likes: 3

**Actual:** Likes: 1

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
