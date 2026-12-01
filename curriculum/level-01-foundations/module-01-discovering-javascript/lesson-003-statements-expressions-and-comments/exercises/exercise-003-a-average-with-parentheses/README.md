# exercise-003-a: Fix the average with parentheses

Type A (explore and modify) · Lesson 3: Statements, expressions and comments

## Objective

Use parentheses to change the order of evaluation.

## Instructions

1. Predict, then press **Run Code**.
2. Add parentheses so the program prints the true average of 80 and 90: `Average: 85`.
3. Keep the numbers 80, 90 and 2 in the calculation.
4. Press **Run Tests**.

## Sample input

Scores 80 and 90

## Expected output

```text
Average: 85
```

## Hints

1. The average adds the scores first, then divides by how many there are.
2. Wrap the addition in parentheses so it happens before the division.
3. const average = (80 + ...) / 2;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
