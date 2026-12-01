# exercise-021-c: Store hours helpers

Type C (build independently) · Lesson 21: Function declarations and expressions

## Objective

Write a declaration and an expression and use both.

## Instructions

1. Write a function declaration `showOpening` that prints `Opens at 9:00`.
2. Write a function expression in `const showClosing` that prints `Closes at 17:00`.
3. Call showOpening then showClosing.
4. Press **Run Tests**.

## Sample input

OPEN and CLOSE

## Expected output

```text
Opens at 9:00
Closes at 17:00
```

## Hints

1. Use the constants inside template literals.
2. The expression form is const showClosing = function () { ... };
3. Call both: showOpening(); showClosing();

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
