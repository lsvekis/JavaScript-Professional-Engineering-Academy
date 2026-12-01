# exercise-066-a: The total is out of date

Type A (explore and modify) · Lesson 66: Understanding application state

## Objective

Derive instead of storing a copy.

## Instructions

1. Predict, then run.
2. Remove the stored total and write `getTotal()` that computes it from `state.prices`; print `Total:` with its result.
3. Press **Run Tests**.

## Sample input

5, 10, then 20

## Expected output

```text
Total: 35
```

## Hints

1. The total can always be computed.
2. reduce adds up an array.
3. const getTotal = () => state.prices.reduce((a, b) => a + b, 0);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
