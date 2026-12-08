# exercise-143-c: A bundle budget check

Type C (build independently) · Lesson 143: Build tools and production bundles

## Objective

Fail a build when chunks exceed their budgets, and explain why.

## Instructions

1. Write `checkBudgets(chunks, budgets)`.
2. Press **Run Tests**.

## Sample input

three chunks

## Expected output

```text
false
vendor 234.4 KB / 200 KB over by 34.4 KB
main 125.0 KB / 150 KB ok
admin 29.3 KB / 50 KB ok
```

## Hints

1. const kb = c.gzipBytes / 1024.
2. budget = budgets[c.name] ?? budgets["*"].
3. Sort a copy by gzipBytes descending.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
