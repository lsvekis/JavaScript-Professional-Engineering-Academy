# exercise-019-b: Multiplication grid

Type B (complete the implementation) · Lesson 19: Nested loops and patterns

## Objective

Combine two counters in a calculation.

## Instructions

1. Use an outer loop for rows and an inner loop for columns, both from 1 to SIZE.
2. Each cell is row × column.
3. Expected lines: `1 2 3`, `2 4 6`, `3 6 9`.
4. Press **Run Tests**.

## Sample input

SIZE = 3

## Expected output

```text
1 2 3
2 4 6
3 6 9
```

## Hints

1. Build a row string or array in the outer loop.
2. Push or add row * col in the inner loop.
3. const cells = []; for (let c = 1; c <= SIZE; c++) cells.push(r * c); console.log(cells.join(" "));

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
