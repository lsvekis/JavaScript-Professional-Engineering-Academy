# debug-026: The leaderboard shows second place as the winner

Category: Off-by-one error · Lesson: 26 Creating and accessing arrays

## Problem

The scores are already sorted from highest to lowest, but the banner names the second-place player as the winner.

## Reproduce

1. Press **Run Code**.
2. Log the whole players array.
3. Check which index the banner reads.

**Expected:** Winner: Ada

**Actual:** Winner: Grace

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
