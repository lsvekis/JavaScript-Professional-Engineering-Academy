# debug-121: Comments show &amp;lt; instead of <

Category: Security · Lesson: 121 Input validation and output encoding

## Problem

A comment containing < shows as &amp;lt; on the page. The escaping function encodes its own output.

## Reproduce

1. Press **Run Code**.
2. Follow the string through each replace.
3. Check which replace runs last.

**Expected:** a &lt; b &amp;&amp; c

**Actual:** a &amp;lt; b &amp;&amp; c

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
