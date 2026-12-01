# exercise-050-a: Add the stopping case

Type A (explore and modify) · Lesson 50: Understanding execution contexts

## Objective

Stop recursion before it overflows the stack.

## Instructions

1. Predict, then run.
2. Add a stopping case so `sumTo(0)` returns 0 and the program prints `10`.
3. Press **Run Tests**.

## Sample input

4

## Expected output

```text
10
```

## Hints

1. When should the calls stop?
2. At n === 0 there is nothing left to add.
3. if (n <= 0) return 0;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
