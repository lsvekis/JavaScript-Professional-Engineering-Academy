# exercise-138-b: Edge-case table

Type B (complete the implementation) · Lesson 138: Reviewing and verifying AI-generated code

## Objective

Run a generated function through an edge-case table and report each result.

## Instructions

1. Write `check(fn, cases)`.
2. Press **Run Tests**.

## Sample input

four cases

## Expected output

```text
✓ "hello world"
✗ "" threw TypeError
✗ "a  b" threw TypeError
✓ "élan vital"
```

## Hints

1. Wrap fn(input) in try/catch.
2. JSON.stringify(input) prints the quotes.
3. e.name gives TypeError.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
