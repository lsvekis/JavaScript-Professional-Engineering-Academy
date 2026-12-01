# exercise-033-a: Compare, do not assign

Type A (explore and modify) · Lesson 33: filter and selection

## Objective

Fix a predicate that assigns instead of comparing.

## Instructions

1. Predict, then run.
2. Fix the predicate so it compares. Expected: `2 closed`.
3. Press **Run Tests**.

## Sample input

three tickets

## Expected output

```text
2 closed
```

## Hints

1. One = assigns.
2. Use === to compare.
3. (t) => t.status === "open"

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
