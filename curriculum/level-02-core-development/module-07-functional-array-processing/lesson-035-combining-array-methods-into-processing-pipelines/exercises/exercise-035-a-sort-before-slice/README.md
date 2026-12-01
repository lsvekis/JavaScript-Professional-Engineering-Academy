# exercise-035-a: Sort before slicing

Type A (explore and modify) · Lesson 35: Combining array methods into processing pipelines

## Objective

Fix the order of steps in a pipeline.

## Instructions

1. Predict, then run.
2. Reorder the steps so the two best reps are chosen: `["Bo", "Di"]`.
3. `sales` must keep its original order (copy before sorting).
4. Press **Run Tests**.

## Sample input

four reps

## Expected output

```text
["Bo", "Di"]
```

## Hints

1. You want the best two of all, not the best of the first two.
2. Copy, sort, then slice.
3. sales.slice().sort(...).slice(0, 2).map(...)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
