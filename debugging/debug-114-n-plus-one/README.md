# debug-114: The order list makes too many queries

Category: Databases · Lesson: 114 Database integration fundamentals

## Problem

Listing 3 orders with their customer names runs 4 queries; with 1,000 orders it would run 1,001. The report should use at most 2 queries.

## Reproduce

1. Press **Run Code**.
2. Read the query count.
3. Find the query inside the loop.

**Expected:** Ada: 2 orders, Sam: 1 orders
queries: 2

**Actual:** queries: 4

## Files

- `broken/main.js`: the code with the bug
- `fixed/main.js`: the corrected code (investigate first)
- `tests/tests.json`: the checks: they fail on broken code and pass on the fix
