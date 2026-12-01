# debug-010: The booking shows 2010 tickets

Category: Type error · Lesson: 10 Type conversion and type checking

## Problem

A booking form adds adult and child tickets. A family of 20 adults and 10 children should see 30 tickets, but the summary says 2010.

## Reproduce

1. Press **Run Code**.
2. Log `typeof adults` and `typeof children`.
3. Think about what + does with text.

**Expected:** Total tickets: 30

**Actual:** Total tickets: 2010

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
