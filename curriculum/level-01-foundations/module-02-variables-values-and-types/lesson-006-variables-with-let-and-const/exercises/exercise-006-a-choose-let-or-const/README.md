# exercise-006-a: Choose let or const

Type A (explore and modify) · Lesson 6: Variables with let and const

## Objective

Decide which variables must be let and which can be const.

## Instructions

1. Predict, then press **Run Code**.
2. Change the declaration of `storeName` to `const`, because it never changes.
3. Keep `visitors` as `let`: it is reassigned.
4. Press **Run Tests**.

## Sample input

None

## Expected output

```text
Corner Shop visitors: 2
```

## Hints

1. A value that is never reassigned should be a const.
2. Only the first line needs to change.
3. const storeName = "Corner Shop";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
