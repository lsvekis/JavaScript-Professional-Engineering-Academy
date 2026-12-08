# debug-145: The p95 latency is impossibly low

Category: Monitoring · Lesson: 145 Monitoring, maintenance and documentation

## Problem

The dashboard shows p95 = 45 ms even though several requests took over a second.

## Reproduce

1. Press **Run Code**.
2. Print the array the percentile is read from.
3. Check whether it is sorted.

**Expected:** p95: 1800 ms

**Actual:** p95: 45 ms

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
