# exercise-004-c: A debug log for a cart

Type C (build independently) · Lesson 4: Using the console and understanding output

## Objective

Design readable diagnostic output for a calculation.

## Instructions

1. Inside a `console.group("Cart")`, print one line per product: `Product A: 50`, `Product B: 40`, `Product C: 45` (price × quantity).
2. End the group, then print `Total: 135`.
3. Every number must be calculated.
4. Press **Run Tests**.

## Sample input

A 25×2, B 40×1, C 15×3

## Expected output

```text
Cart
  Product A: 50
  Product B: 40
  Product C: 45
Total: 135
```

## Hints

1. Store each price and quantity in a constant, then multiply.
2. Call console.group("Cart") before the product lines and console.groupEnd() after them.
3. console.group("Cart");
console.log("Product A:", priceA * qtyA);
// ...
console.groupEnd();

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
