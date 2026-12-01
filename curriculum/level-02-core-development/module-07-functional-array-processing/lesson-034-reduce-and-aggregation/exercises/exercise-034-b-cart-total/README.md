# exercise-034-b: Cart total from objects

Type B (complete the implementation) · Lesson 34: reduce and aggregation

## Objective

Reduce an array of objects to a number.

## Instructions

1. Create `total` with reduce, adding qty × price for each line, starting from 0.
2. Print `Total: $12.00`.
3. Press **Run Tests**.

## Sample input

two lines

## Expected output

```text
Total: $12.00
```

## Hints

1. The accumulator is a number.
2. Add line.qty * line.price each time.
3. cart.reduce((sum, l) => sum + l.qty * l.price, 0)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
