# exercise-124-a: Median, not mean

Type A (explore and modify) · Lesson 124: Measuring JavaScript performance

## Objective

Report the median so one slow outlier does not distort the result.

## Instructions

1. Predict, then run.
2. Sort a copy of the times numerically and take the middle value.
3. Press **Run Tests**.

## Sample input

seven timings

## Expected output

```text
typical time: 21 ms
```

## Hints

1. What does one slow run do to the average?
2. Sort with (a, b) => a - b.
3. sorted[Math.floor(sorted.length / 2)]

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
