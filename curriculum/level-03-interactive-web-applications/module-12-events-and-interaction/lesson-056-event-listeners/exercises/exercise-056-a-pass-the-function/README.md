# exercise-056-a: Pass the function, do not call it

Type A (explore and modify) · Lesson 56: Event listeners

## Objective

Register a handler correctly.

## Instructions

1. Predict, then run.
2. Fix the registration so each click adds a like and the program prints 2.
3. Press **Run Tests**.

## Sample input

two clicks

## Expected output

```text
2
```

## Hints

1. Look at the parentheses after addLike.
2. addEventListener needs the function itself.
3. addEventListener("click", addLike)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
