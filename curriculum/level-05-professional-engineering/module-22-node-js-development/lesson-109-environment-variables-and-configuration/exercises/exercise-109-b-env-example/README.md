# exercise-109-b: Check against .env.example

Type B (complete the implementation) · Lesson 109: Environment variables and configuration

## Objective

Report variables that .env.example lists but the environment is missing.

## Instructions

1. Write `missingVars(exampleText, env)`.
2. Press **Run Tests**.

## Sample input

.env.example and env

## Expected output

```text
["DATABASE_URL", "API_KEY"]
```

## Hints

1. Split into lines and skip blanks and # comments.
2. The name is the text before the first =.
3. Keep names where !env[name].

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
