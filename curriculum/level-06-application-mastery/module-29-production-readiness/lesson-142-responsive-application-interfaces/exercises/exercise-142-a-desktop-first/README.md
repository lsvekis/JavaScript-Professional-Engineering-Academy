# exercise-142-a: Desktop-first breakpoints

Type A (explore and modify) · Lesson 142: Responsive application interfaces

## Objective

See why breakpoint order matters.

## Instructions

1. Predict, then run.
2. Rewrite it mobile first: rules with a min width, checked from the largest down, so the output is 1 2 3 4.
3. Press **Run Tests**.

## Sample input

four widths

## Expected output

```text
1 2 3 4
```

## Hints

1. Use min instead of max.
2. Rules: min 0 -> 1, 600 -> 2, 900 -> 3, 1200 -> 4.
3. Find the last rule whose min <= width (or sort descending and use find).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
