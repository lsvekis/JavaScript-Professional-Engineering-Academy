# debug-134: The test clock is ignored

Category: Patterns · Lesson: 134 Dependency injection

## Problem

The test passes a fixed clock for 1 March, but the invoice is dated from a different clock and the due date is wrong.

## Reproduce

1. Press **Run Code**.
2. Print the date the service uses.
3. Check which clock createInvoices reads.

**Expected:** due 2026-03-31

**Actual:** due 2026-01-31

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
