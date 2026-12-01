# exercise-075-a: Name the magic numbers

Type A (explore and modify) · Lesson 75: Building maintainable browser applications

## Objective

Move literals into configuration.

## Instructions

1. Predict, then run.
2. Create `const CONFIG = { freeShippingFrom: 75, shippingFee: 9.5 }` and use it inside `shippingCost`.
3. Press **Run Tests**.

## Sample input

80 and 20

## Expected output

```text
0 9.5
75
```

## Hints

1. Declare CONFIG before it is used.
2. subtotal >= CONFIG.freeShippingFrom
3. return ... ? 0 : CONFIG.shippingFee;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
