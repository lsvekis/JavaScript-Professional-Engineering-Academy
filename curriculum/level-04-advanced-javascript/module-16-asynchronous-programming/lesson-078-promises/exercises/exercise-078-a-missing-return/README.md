# exercise-078-a: The chain loses its value

Type A (explore and modify) · Lesson 78: Promises

## Objective

Return values from then handlers.

## Instructions

1. Predict, then run.
2. Fix the chain so it prints `doubled: 10`.
3. Press **Run Tests**.

## Sample input

5

## Expected output

```text
doubled: 10
```

## Hints

1. What does the first handler return?
2. Add return before delay(...).
3. Or use a concise arrow: (n) => delay(10, n * 2).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
