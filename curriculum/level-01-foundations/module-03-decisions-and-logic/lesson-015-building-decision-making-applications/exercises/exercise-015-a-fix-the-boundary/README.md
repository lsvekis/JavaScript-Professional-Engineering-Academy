# exercise-015-a: Fix the boundary

Type A (explore and modify) · Lesson 15: Building decision-making applications

## Objective

Correct an off-by-one comparison.

## Instructions

1. Predict, then run.
2. Fix the comparison so an order of exactly 50 ships free.
3. Press **Run Tests**.

## Sample input

total 50

## Expected output

```text
Free shipping
```

## Hints

1. "50 or more" includes 50.
2. Use >= instead of >.
3. if (total >= 50) {

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
