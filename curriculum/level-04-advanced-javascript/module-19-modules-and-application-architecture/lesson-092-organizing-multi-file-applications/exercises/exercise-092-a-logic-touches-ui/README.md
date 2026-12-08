# exercise-092-a: The total function prints instead of returning

Type A (explore and modify) · Lesson 92: Organizing multi-file applications

## Objective

Keep logic free of output so it can be reused.

## Instructions

1. Predict, then run.
2. Make `cartTotal` a pure logic function that returns the number and prints nothing. Only `showTotal` prints.
3. Press **Run Tests**.

## Sample input

two items

## Expected output

```text
Your cart: $21.50
```

## Hints

1. Which function should talk to the user?
2. Only the UI function.
3. Replace the console.log in cartTotal with return total;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
