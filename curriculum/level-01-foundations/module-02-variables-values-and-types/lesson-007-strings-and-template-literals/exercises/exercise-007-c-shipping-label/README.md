# exercise-007-c: Shipping label

Type C (build independently) · Lesson 7: Strings and template literals

## Objective

Combine values into a multi-line label with a template literal.

## Instructions

1. Build one template literal called `label` that spans three lines.
2. Line 1: the customer name in capitals. Line 2: `12 Harbour Road, Port Elm`. Line 3: `Parcels: 2`.
3. Print label with one console.log.
4. Press **Run Tests**.

## Sample input

Given constants

## Expected output

```text
LEE WONG
12 Harbour Road, Port Elm
Parcels: 2
```

## Hints

1. A template literal can contain real line breaks.
2. You can call methods inside ${ }: ${customer.toUpperCase()}.
3. const label = `${customer.toUpperCase()}
${street}, ${city}
Parcels: ${parcels}`;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
