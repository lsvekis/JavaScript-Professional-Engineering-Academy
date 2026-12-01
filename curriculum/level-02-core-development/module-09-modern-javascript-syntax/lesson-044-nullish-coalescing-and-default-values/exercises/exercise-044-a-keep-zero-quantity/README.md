# exercise-044-a: Keep a zero quantity

Type A (explore and modify) · Lesson 44: Nullish coalescing and default values

## Objective

Replace || with ?? where 0 is valid.

## Instructions

1. Predict, then run.
2. Keep the fallback of 1 for missing quantities, but print `Pen x0` here.
3. Press **Run Tests**.

## Sample input

qty 0

## Expected output

```text
Pen x0
```

## Hints

1. Which values does || replace?
2. ?? replaces only null and undefined.
3. item.qty ?? 1

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
