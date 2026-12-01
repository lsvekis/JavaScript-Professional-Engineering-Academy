# exercise-041-a: Fix the destructuring

Type A (explore and modify) · Lesson 41: Destructuring

## Objective

Match destructured names to the object's keys.

## Instructions

1. Predict, then run.
2. Keep the variable names `name` and `writer` but rename from the real keys so it prints `Dune by Frank Herbert`.
3. Press **Run Tests**.

## Sample input

one book

## Expected output

```text
Dune by Frank Herbert
```

## Hints

1. Which keys does book actually have?
2. Rename with key: newName.
3. const { title: name, author: writer } = book;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
