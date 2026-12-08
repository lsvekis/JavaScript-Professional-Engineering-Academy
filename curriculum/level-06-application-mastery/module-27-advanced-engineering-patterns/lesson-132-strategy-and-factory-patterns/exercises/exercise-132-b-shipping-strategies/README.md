# exercise-132-b: Shipping strategies

Type B (complete the implementation) · Lesson 132: Strategy and factory patterns

## Objective

Replace an if/else chain with a strategy map.

## Instructions

1. Create `const strategies = { ... }` and use it in `shippingCost`.
2. Press **Run Tests**.

## Sample input

6 kg

## Expected output

```text
standard 7
express 18
pickup 0
```

## Hints

1. Move each branch into a property.
2. Look up strategies[method].
3. Throw for unknown methods.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
