# exercise-032-a: Return from the callback

Type A (explore and modify) · Lesson 32: map and transformations

## Objective

Fix a map callback that returns nothing.

## Instructions

1. Predict, then run.
2. Make the callback return the capitalised name.
3. Press **Run Tests**.

## Sample input

["ada", "grace"]

## Expected output

```text
["Ada", "Grace"]
```

## Hints

1. What does the callback return?
2. Braces need an explicit return.
3. return n[0].toUpperCase() + n.slice(1);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
