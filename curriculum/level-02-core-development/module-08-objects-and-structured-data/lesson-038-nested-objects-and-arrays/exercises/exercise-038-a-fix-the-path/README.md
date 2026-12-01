# exercise-038-a: Fix the path

Type A (explore and modify) · Lesson 38: Nested objects and arrays

## Objective

Add the missing index to a nested path.

## Instructions

1. Predict, then run and read the error.
2. Fix the path so it prints `Pear`.
3. Press **Run Tests**.

## Sample input

one store

## Expected output

```text
Pear
```

## Hints

1. Log store.shelves. Is it an object or an array?
2. You need to pick a shelf by index first.
3. store.shelves[0].items[1]

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
