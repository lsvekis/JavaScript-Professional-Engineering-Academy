# exercise-109-c: A configuration loader

Type C (build independently) · Lesson 109: Environment variables and configuration

## Objective

Turn a schema into validated, typed, frozen configuration.

## Instructions

1. Write `loadConfig(schema, env)`.
2. Report problems as `NAME is required`, `NAME must be a number` or `NAME must be true or false`.
3. Press **Run Tests**.

## Sample input

schema and env

## Expected output

```text
{"PORT":8080,"DEBUG":false,"DATABASE_URL":"postgres://localhost/app"}
Invalid configuration: PORT must be a number; DEBUG must be true or false; DATABASE_URL is required
```

## Hints

1. Loop over Object.entries(schema) in order.
2. Collect problems in an array; throw once at the end.
3. Convert with Number(raw) and raw === "true".

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
