# debug-139: The refactored report reorders the list

Category: AI-assisted development · Lesson: 139 Debugging and refactoring with AI

## Problem

After an assistant 'simplified' topScore, the leaderboard (printed after the report) is shown in a different order.

## Reproduce

1. Press **Run Code**.
2. Compare the leaderboard before and after calling topScore.
3. Check whether topScore changes its input.

**Expected:** top: 92
board: Ada 75, Sam 92, Zoe 81

**Actual:** top: 92
board: Sam 92, Zoe 81, Ada 75

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
