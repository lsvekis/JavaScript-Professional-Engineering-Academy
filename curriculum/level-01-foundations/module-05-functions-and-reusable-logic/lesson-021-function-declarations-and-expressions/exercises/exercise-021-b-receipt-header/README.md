# exercise-021-b: Receipt header function

Type B (complete the implementation) · Lesson 21: Function declarations and expressions

## Objective

Move repeated code into a function.

## Instructions

1. Create a function declaration `printHeader` that prints the three header lines.
2. Call it before each order line. The output must stay the same.
3. Press **Run Tests**.

## Sample input

two orders

## Expected output

```text
header, Order 1, header, Order 2
```

## Hints

1. Which three lines repeat?
2. Put them in function printHeader() { ... }.
3. printHeader(); console.log("Order 1: Latte"); printHeader(); console.log("Order 2: Mocha");

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
