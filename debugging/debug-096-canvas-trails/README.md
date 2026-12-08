# debug-096: The moving box leaves a trail

Category: Canvas · Lesson: 96 Canvas and graphical applications

## Problem

A box should move across the canvas, but every old position stays visible, leaving a smear.

## Reproduce

1. Press **Run Code** and look at the preview.
2. Check the pixel where the box started.
3. Look at what each frame does before drawing.

**Expected:** start pixel cleared: true

**Actual:** start pixel cleared: false

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
