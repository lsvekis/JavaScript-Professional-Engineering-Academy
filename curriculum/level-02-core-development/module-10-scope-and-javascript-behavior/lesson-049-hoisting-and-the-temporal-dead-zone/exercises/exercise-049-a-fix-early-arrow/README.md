# exercise-049-a: Fix the early call

Type A (explore and modify) · Lesson 49: Hoisting and the temporal dead zone

## Objective

Order code so a const function is defined before use.

## Instructions

1. Predict, then run.
2. Keep `double` as a const arrow function and reorder the lines so it prints `42`.
3. Press **Run Tests**.

## Sample input

21

## Expected output

```text
42
```

## Hints

1. Which line runs first?
2. const values cannot be used before their line.
3. Put the const line first.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
