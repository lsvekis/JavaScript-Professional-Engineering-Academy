# exercise-091-b: A validation module

Type B (complete the implementation) · Lesson 91: ES module imports and exports

## Objective

Write module source with named exports and use it.

## Instructions

1. Fill in the module source with the three named exports.
2. `validate` must use the other two functions.
3. Press **Run Tests**.

## Sample input

two forms

## Expected output

```text
[]
["name is required", "email is invalid"]
```

## Hints

1. Inside a template literal, avoid backticks in the module code: use quotes.
2. export function isEmail(t) { return /^[^@]+@[^@]+\.[^@]+$/.test(t); }
3. validate checks name first, then email, pushing messages into an array.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
