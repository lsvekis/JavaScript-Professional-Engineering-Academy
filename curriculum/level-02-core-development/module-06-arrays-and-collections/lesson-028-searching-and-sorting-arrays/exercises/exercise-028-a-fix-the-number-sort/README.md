# exercise-028-a: Fix the number sort

Type A (explore and modify) · Lesson 28: Searching and sorting arrays

## Objective

Add a compare function for numbers.

## Instructions

1. Predict, then run.
2. Add a compare function so the times sort from smallest to largest.
3. Press **Run Tests**.

## Sample input

[120, 15, 9, 45]

## Expected output

```text
Fastest first: 9, 15, 45, 120
```

## Hints

1. Default sort compares strings.
2. Pass a function that returns a - b.
3. times.sort((a, b) => a - b);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
