# debug-122: A profile link runs script

Category: Security · Lesson: 122 Cross-site scripting and unsafe DOM operations

## Problem

A user set their website to a javascript: URL. Clicking the profile link would run it. Only https links should be created.

## Reproduce

1. Press **Run Code**.
2. Read the href of each link.
3. Check how the URL is validated.

**Expected:** links: 1
https://sam.example/

**Actual:** links: 2 (one is javascript:)

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
