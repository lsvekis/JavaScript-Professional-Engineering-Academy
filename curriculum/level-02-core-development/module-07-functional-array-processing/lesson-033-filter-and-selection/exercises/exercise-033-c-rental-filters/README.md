# exercise-033-c: Rental search filters

Type C (build independently) · Lesson 33: filter and selection

## Objective

Combine named predicates and check the results with some and every.

## Instructions

1. Write predicates `hasBeds(n)` (returns a predicate for at least n beds), `underBudget(max)` and `allowsPets`.
2. Filter rentals with at least 2 beds, under 1700 and allowing pets; print their ids: `A, D`.
3. Print whether every match allows pets and whether some match is under 1500: `true true`.
4. Press **Run Tests**.

## Sample input

four rentals

## Expected output

```text
A, D
true true
```

## Hints

1. hasBeds = (n) => (r) => r.beds >= n returns a function.
2. Chain filters or combine with && in one predicate.
3. matches.every(allowsPets), matches.some(underBudget(1500))

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
