# debug-013: Every customer is Bronze

Category: Logic error · Lesson: 13 If, else if and else

## Problem

A loyalty program has Gold (1000+ points), Silver (500+) and Bronze (100+). A customer with 1,250 points is shown as Bronze.

## Reproduce

1. Press **Run Code**.
2. Trace the chain for 1250 points: which condition is checked first?
3. Use **Visualize** to watch which branch runs.

**Expected:** Tier: Gold

**Actual:** Tier: Bronze

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
