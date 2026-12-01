# debug-056: Pausing the game does not stop the keys

Category: Listener cleanup · Lesson: 56 Event listeners

## Problem

Pressing Space should add a point until Pause is clicked. After pausing, Space still adds points.

## Reproduce

1. Press **Run Code**.
2. Look at the score after the pause.
3. Compare the function passed to addEventListener with the one passed to removeEventListener.

**Expected:** Score: 1

**Actual:** Score: 2

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
