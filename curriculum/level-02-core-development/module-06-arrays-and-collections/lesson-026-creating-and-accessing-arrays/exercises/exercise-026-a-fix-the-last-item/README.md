# exercise-026-a: Fix the last item

Type A (explore and modify) · Lesson 26: Creating and accessing arrays

## Objective

Read the last element correctly.

## Instructions

1. Predict, then run.
2. Fix the index so the program prints `Last task: Ship`.
3. Press **Run Tests**.

## Sample input

four tasks

## Expected output

```text
Last task: Ship
```

## Hints

1. How many elements are there, and what is the highest index?
2. The last index is always length - 1.
3. tasks[tasks.length - 1] or tasks.at(-1)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
