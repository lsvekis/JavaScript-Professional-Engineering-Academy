# exercise-039-a: Copy before changing

Type A (explore and modify) · Lesson 39: Object copying and reference behavior

## Objective

Replace a shared reference with a copy.

## Instructions

1. Predict, then run.
2. Change one line so `prices` keeps its original values.
3. Press **Run Tests**.

## Sample input

[10, 20, 30]

## Expected output

```text
[10, 20, 30] [5, 10, 15]
```

## Hints

1. discounted = prices copies the reference.
2. Create a new array with the same elements.
3. const discounted = [...prices];

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
