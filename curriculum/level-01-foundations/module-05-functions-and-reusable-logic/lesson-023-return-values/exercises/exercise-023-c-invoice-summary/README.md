# exercise-023-c: Invoice summary

Type C (build independently) · Lesson 23: Return values

## Objective

Return an object from a pure function and print it outside.

## Instructions

1. Write a pure function `summarise(lines, taxRate)` that returns `{ subtotal, tax, total }` and does not print.
2. Call it with taxRate 0.1 and print `Subtotal 70.00, tax 7.00, total 77.00` outside the function.
3. Press **Run Tests**.

## Sample input

three lines, 10% tax

## Expected output

```text
Subtotal 70.00, tax 7.00, total 77.00
```

## Hints

1. Loop over lines inside the function to build subtotal.
2. tax = subtotal * taxRate; total = subtotal + tax.
3. return { subtotal, tax, total }; then use toFixed(2) when printing.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
