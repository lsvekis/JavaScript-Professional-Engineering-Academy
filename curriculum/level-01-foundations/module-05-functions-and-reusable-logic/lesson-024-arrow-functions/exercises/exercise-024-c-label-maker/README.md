# exercise-024-c: Product label maker

Type C (build independently) · Lesson 24: Arrow functions

## Objective

Combine arrow functions and callbacks.

## Instructions

1. Write an arrow function `toLabel` that takes a product and returns `"Tea: $3.50"`.
2. Use `products.map(toLabel)` and print the labels joined with ` | `.
3. Expected: `Tea: $3.50 | Coffee: $4.00 | Juice: $2.75`.
4. Press **Run Tests**.

## Sample input

three products

## Expected output

```text
Tea: $3.50 | Coffee: $4.00 | Juice: $2.75
```

## Hints

1. toLabel receives one product object.
2. Use a template literal with product.price.toFixed(2).
3. const toLabel = (p) => `${p.name}: $${p.price.toFixed(2)}`;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
