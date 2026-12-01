# exercise-072-a: The component only works once

Type A (explore and modify) · Lesson 72: Reusable UI components

## Objective

Use props instead of globals.

## Instructions

1. Predict, then run.
2. Make Greeting use the data passed to it.
3. Press **Run Tests**.

## Sample input

{ name: "Lin" }

## Expected output

```text
Hello, Lin
```

## Hints

1. Add a parameter.
2. function Greeting(person) { ... person.name ... }
3. Or destructure: function Greeting({ name }).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
