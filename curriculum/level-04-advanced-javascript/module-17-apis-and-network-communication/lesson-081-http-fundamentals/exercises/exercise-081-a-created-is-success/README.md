# exercise-081-a: A new todo is reported as an error

Type A (explore and modify) · Lesson 81: HTTP fundamentals

## Objective

Use res.ok to detect success.

## Instructions

1. Predict, then run.
2. Fix the success check so any 2xx status counts as success.
3. Press **Run Tests**.

## Sample input

POST /todos

## Expected output

```text
Created!
```

## Hints

1. Which statuses mean success?
2. All of 200 to 299.
3. Use if (!res.ok).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
