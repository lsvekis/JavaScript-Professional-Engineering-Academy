# exercise-070-a: The note is not saved

Type A (explore and modify) · Lesson 70: IndexedDB fundamentals

## Objective

Use the right transaction mode.

## Instructions

1. Predict, then run.
2. Open the transaction in the mode that allows writing.
3. Press **Run Tests**.

## Sample input

one note

## Expected output

```text
saved: yes
```

## Hints

1. What is the default mode?
2. transaction takes a second argument.
3. transaction("notes", "readwrite")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
