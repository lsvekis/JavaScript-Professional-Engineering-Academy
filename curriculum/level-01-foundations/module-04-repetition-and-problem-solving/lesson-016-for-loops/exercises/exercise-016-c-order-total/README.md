# exercise-016-c: Order total

Type C (build independently) · Lesson 16: For loops

## Objective

Accumulate a total with a loop.

## Instructions

1. Loop over the indexes and add `quantities[i] * unitPrices[i]` to a variable `total`.
2. Print `Order total: $25.50` using toFixed(2).
3. Press **Run Tests**.

## Sample input

three lines

## Expected output

```text
Order total: $25.50
```

## Hints

1. Start total at 0 with let.
2. Both arrays share the same index i.
3. total += quantities[i] * unitPrices[i];

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
