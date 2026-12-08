# exercise-109-a: "false" is truthy

Type A (explore and modify) · Lesson 109: Environment variables and configuration

## Objective

Read a boolean environment variable correctly.

## Instructions

1. Predict, then run.
2. Treat only the string `"true"` as on.
3. Press **Run Tests**.

## Sample input

MAINTENANCE=false

## Expected output

```text
Site is open
```

## Hints

1. What type is every env value?
2. Compare with the string "true".
3. if (process.env.MAINTENANCE === "true")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
