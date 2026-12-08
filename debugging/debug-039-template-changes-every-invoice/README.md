# debug-039: Every invoice ends up with the same customer

Category: Shared reference · Lesson: 39 Object copying and reference behavior

## Problem

Two invoices are created from one template, but after filling the second, both show Grace as the customer.

## Reproduce

1. Press **Run Code**.
2. Check whether inv1.customer === inv2.customer.
3. Look at how the template is copied.

**Expected:** Ada Grace

**Actual:** Grace Grace

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
