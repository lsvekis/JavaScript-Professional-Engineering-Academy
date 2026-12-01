# exercise-011-c: Price rule checks

Type C (build independently) · Lesson 11: Comparison operators

## Objective

Express business rules as comparisons.

## Instructions

1. Create three booleans: `withinBudget` (price at most budget), `meetsMinimum` (price at least minimumOrder) and `isRoundAmount` (price divisible by 10, using %).
2. Print `true true true` with one console.log.
3. Press **Run Tests**.

## Sample input

price 120, budget 150, minimum 25

## Expected output

```text
true true true
```

## Hints

1. At most is <=, at least is >=.
2. A number is divisible by 10 when the remainder is 0.
3. const isRoundAmount = price % 10 === 0;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
