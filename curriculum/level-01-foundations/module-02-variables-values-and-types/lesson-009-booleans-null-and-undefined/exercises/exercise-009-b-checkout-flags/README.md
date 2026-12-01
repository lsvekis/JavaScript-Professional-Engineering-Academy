# exercise-009-b: Checkout flags

Type B (complete the implementation) · Lesson 9: Booleans, null and undefined

## Objective

Create well-named boolean variables from comparisons.

## Instructions

1. Replace each `false` with a comparison.
2. The output must be `Empty: false Free shipping: true`.
3. Press **Run Tests**.

## Sample input

cartTotal 72, itemsInCart 3

## Expected output

```text
Empty: false Free shipping: true
```

## Hints

1. A comparison such as `itemsInCart === 0` already gives true or false.
2. Free shipping uses `>=` with 50.
3. const hasFreeShipping = cartTotal >= 50;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
