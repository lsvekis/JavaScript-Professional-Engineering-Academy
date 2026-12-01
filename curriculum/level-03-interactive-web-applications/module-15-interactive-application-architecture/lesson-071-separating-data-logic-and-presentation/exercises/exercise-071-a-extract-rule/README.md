# exercise-071-a: Pull the rule out of the handler

Type A (explore and modify) · Lesson 71: Separating data, logic and presentation

## Objective

Move logic into a pure function.

## Instructions

1. Predict, then run.
2. Create a pure function `canEnter(age)` that returns `true` for 18 or more, and use it inside the handler.
3. Press **Run Tests**.

## Sample input

17

## Expected output

```text
true
```

## Hints

1. const canEnter = (age) => age >= 18; (or a function declaration)
2. The handler calls canEnter(age).
3. canEnter must not read the DOM.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
