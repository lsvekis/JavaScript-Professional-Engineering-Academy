# debug-058: The menu closes as soon as it opens

Category: Propagation · Lesson: 58 Event bubbling and capturing

## Problem

Clicking Options should open the menu, and clicking anywhere else should close it. The menu never appears.

## Reproduce

1. Press **Run Code**.
2. Log inside both listeners.
3. Ask which element the Options click reaches after the button.

**Expected:** menu open: true

**Actual:** menu open: false

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
