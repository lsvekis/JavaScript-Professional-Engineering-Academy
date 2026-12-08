# debug-147: The counter shows the old number

Category: Portfolio · Lesson: 147 Building a complete application

## Problem

After booking, the class still shows the old number of places left until another action happens.

## Reproduce

1. Press **Run Code**.
2. Compare the state with what was rendered.
3. Check when render is called.

**Expected:** Yoga: 3 left
Yoga: 2 left

**Actual:** Yoga: 3 left
Yoga: 3 left

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
