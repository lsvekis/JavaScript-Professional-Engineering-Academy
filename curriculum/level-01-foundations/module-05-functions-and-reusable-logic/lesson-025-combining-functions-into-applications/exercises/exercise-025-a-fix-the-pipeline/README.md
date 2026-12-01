# exercise-025-a: Fix the pipeline order

Type A (explore and modify) · Lesson 25: Combining functions into applications

## Objective

Compose functions in the right order.

## Instructions

1. Predict, then run.
2. Reorder the calls so the program prints `$15.00`.
3. Press **Run Tests**.

## Sample input

"7.5"

## Expected output

```text
$15.00
```

## Hints

1. The innermost call runs first.
2. Formatting should be the last step.
3. format(double(parse("7.5")))

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
