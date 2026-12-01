# exercise-008-c: Temperature and distance converter

Type C (build independently) · Lesson 8: Numbers and mathematical operations

## Objective

Write formulas with the right precedence and round the results.

## Instructions

1. Create `celsius` (30) and `km` (10).
2. Print `86 °F` and `6.2 miles`, both calculated.
3. Round the miles to one decimal with `Math.round(x * 10) / 10` or `toFixed(1)`.
4. Press **Run Tests**.

## Sample input

celsius 30, km 10

## Expected output

```text
86 °F
6.2 miles
```

## Hints

1. Multiplication and division happen before + 32, which is what the formula needs.
2. To round to one decimal: multiply by 10, round, divide by 10.
3. const miles = Math.round(km * 0.621371 * 10) / 10;
console.log(`${miles} miles`);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
