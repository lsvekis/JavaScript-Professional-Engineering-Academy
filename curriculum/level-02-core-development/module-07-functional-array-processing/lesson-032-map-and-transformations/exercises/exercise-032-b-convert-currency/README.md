# exercise-032-b: Convert currency

Type B (complete the implementation) · Lesson 32: map and transformations

## Objective

Map numbers to formatted strings.

## Instructions

1. Create `euros` with map: multiply by RATE and format as `€` plus two decimals.
2. Print `€9.00, €40.95, €2.70`.
3. `usd` must not change.
4. Press **Run Tests**.

## Sample input

[10, 45.5, 3]

## Expected output

```text
€9.00, €40.95, €2.70
```

## Hints

1. One callback: number in, string out.
2. (x * RATE).toFixed(2)
3. const euros = usd.map((x) => "€" + (x * RATE).toFixed(2));

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
