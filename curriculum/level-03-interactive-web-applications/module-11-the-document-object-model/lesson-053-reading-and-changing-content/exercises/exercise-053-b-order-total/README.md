# exercise-053-b: Order total

Type B (complete the implementation) · Lesson 53: Reading and changing content

## Objective

Read inputs, convert them and write a result.

## Instructions

1. Convert both values to numbers, multiply them and show `Total: $13.50` in `#total` with two decimals.
2. Press **Run Tests**.

## Sample input

price 4.5, quantity 3

## Expected output

```text
#total shows Total: $13.50
```

## Hints

1. Number(price.value)
2. Multiply, then toFixed(2).
3. total.textContent = `Total: $${(Number(price.value) * Number(qty.value)).toFixed(2)}`;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
