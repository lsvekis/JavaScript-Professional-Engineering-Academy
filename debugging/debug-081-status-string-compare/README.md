# debug-081: Every product looks missing

Category: HTTP status · Lesson: 81 HTTP fundamentals

## Problem

A stock checker should print each product's stock, but it reports every product as missing, even ones that exist.

## Reproduce

1. Press **Run Code**.
2. Log res.status and typeof res.status.
3. Compare with the value in the if.

**Expected:** Desk lamp: 12 in stock
Product 99: missing

**Actual:** Product 1: missing
Product 99: missing

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
