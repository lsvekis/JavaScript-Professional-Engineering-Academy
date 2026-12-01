# exercise-004-b: Warn when stock is low

Type B (complete the implementation) · Lesson 4: Using the console and understanding output

## Objective

Use the right log level for each message.

## Instructions

1. Below the first log, print `Low stock: 2 left` with `console.warn`, building it from `stock`.
2. Then print `Reorder required` with `console.error`.
3. Press **Run Tests**. The tests check both the text and the log level.

## Sample input

stock = 2

## Expected output

```text
Stock level: 2
[warn] Low stock: 2 left
[error] Reorder required
```

## Hints

1. console.warn and console.error work just like console.log.
2. Use console.warn("Low stock:", stock, "left") so the number comes from the variable.
3. console.warn("Low stock:", stock, "left");
console.error("...");

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
