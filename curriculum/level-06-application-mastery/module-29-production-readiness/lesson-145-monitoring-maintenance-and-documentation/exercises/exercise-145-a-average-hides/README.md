# exercise-145-a: The average that hides the outage

Type A (explore and modify) · Lesson 145: Monitoring, maintenance and documentation

## Objective

See why percentiles matter.

## Instructions

1. Predict, then run.
2. Also print `p90: <value> ms` and `max: <value> ms` using the sorted list (p90 is the 9th of 10 sorted values).
3. Press **Run Tests**.

## Sample input

ten response times

## Expected output

```text
mean: 590 ms
p90: 100 ms
max: 5000 ms
```

## Hints

1. Sort a copy numerically.
2. The 9th value is index 8.
3. Math.max(...ms) for the maximum.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
