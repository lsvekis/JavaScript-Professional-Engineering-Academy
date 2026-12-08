# exercise-107-a: Shared module state

Type A (explore and modify) · Lesson 107: Node.js modules and runtime behavior

## Objective

See how a cached module shares state, and fix it with a factory.

## Instructions

1. Predict, then run.
2. Change the module to export `createCart()`, a factory that makes a new items array each call.
3. Create one cart per user so Bob's count is 0.
4. Press **Run Tests**.

## Sample input

two carts

## Expected output

```text
bob has 0
```

## Hints

1. The module body runs only once.
2. Move `const items = []` inside a function.
3. module.exports = { createCart() { const items = []; return { add: ..., count: ... }; } }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
