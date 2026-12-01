# exercise-008-b: Split the bill

Type B (complete the implementation) · Lesson 8: Numbers and mathematical operations

## Objective

Use Math.ceil to split a bill fairly into cents.

## Instructions

1. Work in cents: `bill * 100 / people`, round up with `Math.ceil`, then divide by 100.
2. The output must be `Each pays: 33.34`.
3. Press **Run Tests**.

## Sample input

bill 100, people 3

## Expected output

```text
Each pays: 33.34
```

## Hints

1. 33.333... rounded up to the next cent is 33.34.
2. Math.ceil only rounds to whole numbers, so scale to cents first.
3. const share = Math.ceil(bill * 100 / people) / 100;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
