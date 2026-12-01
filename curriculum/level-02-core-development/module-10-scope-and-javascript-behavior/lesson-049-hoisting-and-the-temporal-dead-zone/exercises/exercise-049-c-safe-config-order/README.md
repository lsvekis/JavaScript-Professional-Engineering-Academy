# exercise-049-c: Safe initialisation order

Type C (build independently) · Lesson 49: Hoisting and the temporal dead zone

## Objective

Structure code so nothing is used in its TDZ.

## Instructions

1. Declare `const DEFAULTS = { currency: "GBP", decimals: 2 }`.
2. Write a function declaration `formatMoney(amount, options = DEFAULTS)` that returns e.g. `"12.50 GBP"` using options.decimals and options.currency.
3. Declare constants and functions before the code that calls them. Print `formatMoney(12.5)` and `formatMoney(3, { currency: "JPY", decimals: 0 })`.
4. Press **Run Tests**.

## Sample input

two amounts

## Expected output

```text
12.50 GBP
3 JPY
```

## Hints

1. Default parameters are evaluated at call time, after DEFAULTS exists.
2. amount.toFixed(options.decimals)
3. Put the console.log lines at the bottom.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
