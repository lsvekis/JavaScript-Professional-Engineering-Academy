# exercise-022-c: Price with tax

Type C (build independently) · Lesson 22: Parameters and arguments

## Objective

Design a function with three parameters and a default.

## Instructions

1. Write `printPrice(name, quantity, unitPrice, taxRate = 0.1)`.
2. It prints `name: quantity x $unit + tax = $total` with money to 2 decimals, where total = quantity × unitPrice × (1 + taxRate).
3. Call `printPrice("Mug", 2, 8)` and `printPrice("Book", 1, 20, 0)`.
4. Press **Run Tests**.

## Sample input

two calls

## Expected output

```text
Mug: 2 x $8.00 + tax = $17.60
Book: 1 x $20.00 + tax = $20.00
```

## Hints

1. Calculate total inside the function first.
2. Use toFixed(2) for unitPrice and total.
3. const total = quantity * unitPrice * (1 + taxRate);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
