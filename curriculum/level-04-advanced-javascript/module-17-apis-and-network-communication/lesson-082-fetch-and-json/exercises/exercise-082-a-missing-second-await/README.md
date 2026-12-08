# exercise-082-a: The list has no length

Type A (explore and modify) · Lesson 82: Fetch and JSON

## Objective

Await the body as well as the response.

## Instructions

1. Predict, then run.
2. Fix the code so it prints `2 outdoor products`.
3. Press **Run Tests**.

## Sample input

category=outdoor

## Expected output

```text
2 outdoor products
```

## Hints

1. What does res.json() return?
2. A promise.
3. const products = await res.json();

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
