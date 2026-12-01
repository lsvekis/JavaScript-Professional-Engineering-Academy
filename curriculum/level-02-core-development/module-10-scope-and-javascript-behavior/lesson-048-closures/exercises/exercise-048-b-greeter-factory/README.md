# exercise-048-b: Greeter factory

Type B (complete the implementation) · Lesson 48: Closures

## Objective

Write a function that returns a configured function.

## Instructions

1. `makeGreeter(greeting)` returns a function `(name) => "GREETING, NAME!"`.
2. Expected output: `Hi, Ada!`.
3. Press **Run Tests**.

## Sample input

Hi, Ada

## Expected output

```text
Hi, Ada!
```

## Hints

1. Return a function.
2. It can read greeting from the outer scope.
3. return (name) => `${greeting}, ${name}!`;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
