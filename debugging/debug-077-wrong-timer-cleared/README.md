# debug-077: The toast message never disappears

Category: Timers · Lesson: 77 Callbacks and timers

## Problem

Each notification should disappear after 40 ms, and a newer notification should replace the old one. The second hide timer never seems to run its cleanup correctly and both messages stay visible.

## Reproduce

1. Press **Run Code**.
2. Log the timer ids.
3. Check which id clearTimeout receives.

**Expected:** showing: Saved
showing: Sent
visible: none

**Actual:** showing: Saved
showing: Sent
visible: Sent

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
