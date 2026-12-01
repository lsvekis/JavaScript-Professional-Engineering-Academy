# exercise-049-b: Predict the hoisting

Type B (complete the implementation) · Lesson 49: Hoisting and the temporal dead zone

## Objective

Record what each early access produces.

## Instructions

1. Fill `answers` with the result of each early access: the printed value, or the error name.
2. Expected: `declaration | undefined | ReferenceError`.
3. Press **Run Tests**.

## Sample input

None

## Expected output

```text
declaration | undefined | ReferenceError
```

## Hints

1. Function declarations are fully hoisted.
2. var is hoisted as undefined.
3. let is in the TDZ.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
