# debug-062: Pressing Enter does not add the item

Category: Form submission · Lesson: 62 Input events and form submission

## Problem

Clicking Add works, but pressing Enter in the field reloads the page instead of adding the item.

## Reproduce

1. Press **Run Code** (it submits the form the way Enter does).
2. Notice which listener runs.
3. Ask which event Enter triggers.

**Expected:** Items: 1

**Actual:** Items: 0 (and in a real page, a reload)

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
