# debug-093: Production is missing a package

Category: Dependencies · Lesson: 93 Dependency management

## Problem

A deployment script installs only runtime dependencies. The checker should report which packages production will be missing, but it says everything is fine.

## Reproduce

1. Press **Run Code**.
2. Compare the packages the app imports with the ones installed in production.
3. Check which lists the checker reads.

**Expected:** missing in production: date-tools

**Actual:** missing in production: none

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
