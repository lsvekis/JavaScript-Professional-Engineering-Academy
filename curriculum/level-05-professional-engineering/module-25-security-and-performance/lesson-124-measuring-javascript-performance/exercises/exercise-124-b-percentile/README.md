# exercise-124-b: A percentile function

Type B (complete the implementation) · Lesson 124: Measuring JavaScript performance

## Objective

Compute percentiles using the nearest-rank method.

## Instructions

1. Write `percentile(values, p)`.
2. Press **Run Tests**.

## Sample input

ten latencies

## Expected output

```text
100 300 1500 null
```

## Hints

1. const sorted = [...values].sort((a, b) => a - b);
2. Math.max(1, Math.ceil(p / 100 * sorted.length))
3. if (!values.length) return null;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
