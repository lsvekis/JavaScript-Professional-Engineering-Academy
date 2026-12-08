# exercise-091-c: Two modules that depend on each other in one direction

Type C (build independently) · Lesson 91: ES module imports and exports

## Objective

Build a module that imports another.

## Instructions

1. Create both module URLs; the second module's source must contain `import { convert } from "<currencyUrl>"`.
2. Print the two price tags.
3. Press **Run Tests**.

## Sample input

29.99 EUR, 10 JPY

## Expected output

```text
29.99 USD = 26.99 EUR
10 USD = 1500 JPY
```

## Hints

1. Use a template literal to put currencyUrl inside the second source: import { convert } from "${currencyUrl}";
2. Math.round(amount * RATES[to] * 100) / 100
3. const { default: priceTag } = await import(priceUrl);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
