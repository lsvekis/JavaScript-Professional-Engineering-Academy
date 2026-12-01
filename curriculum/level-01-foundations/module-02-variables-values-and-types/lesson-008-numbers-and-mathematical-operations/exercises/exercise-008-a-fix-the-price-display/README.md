# exercise-008-a: Fix the price display

Type A (explore and modify) · Lesson 8: Numbers and mathematical operations

## Objective

Format a floating-point result for display.

## Instructions

1. Predict, then run.
2. Use `toFixed(2)` so the output is `Total: $0.30`.
3. Do not change price or quantity.
4. Press **Run Tests**.

## Sample input

price 0.1, quantity 3

## Expected output

```text
Total: $0.30
```

## Hints

1. Rounding should happen when the value is shown.
2. toFixed(2) returns a string with two decimals.
3. console.log("Total: $" + total.toFixed(2));

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
