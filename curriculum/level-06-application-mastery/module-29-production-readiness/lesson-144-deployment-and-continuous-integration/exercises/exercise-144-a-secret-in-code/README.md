# exercise-144-a: The configuration in the code

Type A (explore and modify) · Lesson 144: Deployment and continuous integration

## Objective

Move an environment-specific value to configuration.

## Instructions

1. Predict, then run.
2. Read the URL from env.API_BASE_URL instead of hard-coding it.
3. Press **Run Tests**.

## Sample input

staging environment

## Expected output

```text
https://staging-api.example.com/orders
```

## Hints

1. Remove the hard-coded value.
2. const API_BASE_URL = env.API_BASE_URL;
3. Real apps read process.env and validate it at start-up.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
