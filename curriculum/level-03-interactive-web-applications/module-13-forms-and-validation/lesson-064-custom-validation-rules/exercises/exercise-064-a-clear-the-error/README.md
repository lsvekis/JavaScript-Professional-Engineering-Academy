# exercise-064-a: The error never clears

Type A (explore and modify) · Lesson 64: Custom validation rules

## Objective

Reset setCustomValidity on success.

## Instructions

1. Predict, then run.
2. Make validate clear the error when the value is long enough.
3. Press **Run Tests**.

## Sample input

Jo, then Jojo

## Expected output

```text
true
```

## Hints

1. setCustomValidity keeps its message until you change it.
2. An empty string means valid.
3. nick.setCustomValidity(nick.value.length < 3 ? "Too short" : "");

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
