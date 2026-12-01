# exercise-047-a: Pass the value in

Type A (explore and modify) · Lesson 47: Lexical environments

## Objective

Use a parameter instead of relying on the caller's scope.

## Instructions

1. Predict, then run.
2. Give `greet` a `name` parameter and pass it from `welcome`, so it prints `Hello, Grace`.
3. Press **Run Tests**.

## Sample input

Grace

## Expected output

```text
Hello, Grace
```

## Hints

1. greet cannot see welcome's variables.
2. Parameters carry values into a function.
3. function greet(name) ... return greet(name);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
