# exercise-129-b: Money in cents

Type B (complete the implementation) · Lesson 129: Modeling application data

## Objective

Convert prices to integer cents and total them exactly.

## Instructions

1. Write `toCents` and `formatCents`.
2. Avoid floating-point sums: convert to cents first.
3. Press **Run Tests**.

## Sample input

three prices

## Expected output

```text
130029 $1,300.29
```

## Hints

1. Remove $ and commas, then Math.round(Number(text) * 100).
2. Use (cents / 100).toLocaleString("en-US", { minimumFractionDigits: 2 }) or Intl.NumberFormat.
3. new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format(cents / 100)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
