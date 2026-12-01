# exercise-022-b: Shipping label with a default

Type B (complete the implementation) · Lesson 22: Parameters and arguments

## Objective

Use a default parameter.

## Instructions

1. Give `country` the default value "Canada".
2. The output must be `Ada Lovelace, UK` then `Grace Hopper, Canada`.
3. Press **Run Tests**.

## Sample input

two calls

## Expected output

```text
Ada Lovelace, UK
Grace Hopper, Canada
```

## Hints

1. The second call has no country, so it is undefined.
2. Defaults go in the parameter list.
3. function shippingLabel(name, country = "Canada")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
