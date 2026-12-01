# exercise-068-a: The counter shows 11

Type A (explore and modify) · Lesson 68: Local storage and session storage

## Objective

Convert stored strings.

## Instructions

1. Predict, then run.
2. Convert the stored value so the count becomes 2.
3. Press **Run Tests**.

## Sample input

stored "1"

## Expected output

```text
2
```

## Hints

1. getItem always returns a string or null.
2. Number(...)
3. let count = Number(localStorage.getItem("count"));

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
