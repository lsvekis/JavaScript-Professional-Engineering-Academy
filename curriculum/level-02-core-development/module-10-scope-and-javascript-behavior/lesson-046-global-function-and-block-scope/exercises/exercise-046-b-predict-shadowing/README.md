# exercise-046-b: Untangle shadowing

Type B (complete the implementation) · Lesson 46: Global, function and block scope

## Objective

Rename shadowed variables so each value is clear.

## Instructions

1. The function should use the outer discount of 5, plus an extra member discount of 10.
2. Rename the inner variable to `memberDiscount` and subtract both, so it prints `35 5`.
3. Press **Run Tests**.

## Sample input

base 50

## Expected output

```text
35 5
```

## Hints

1. Inside price, discount means the inner one.
2. Rename it so the outer one is visible.
3. return base - discount - memberDiscount;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
