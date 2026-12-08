# debug-143: Users keep the old version after a release

Category: Build tools · Lesson: 143 Build tools and production bundles

## Problem

After every release some users run old code for days. The build script names files with a hash, but the name does not change when the content does.

## Reproduce

1. Press **Run Code**.
2. Compare the names for v1 and v2.
3. Look at what the hash is calculated from.

**Expected:** v1: app.a689.js
v2: app.aa4a.js
changed: true

**Actual:** v1 and v2 have the same name

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
