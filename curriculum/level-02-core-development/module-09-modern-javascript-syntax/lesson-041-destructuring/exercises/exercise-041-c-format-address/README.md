# exercise-041-c: Format an address

Type C (build independently) · Lesson 41: Destructuring

## Objective

Destructure nested parameters with defaults.

## Instructions

1. `formatAddress` takes an object and returns `"street, city, country"`, with country defaulting to "UK".
2. If called with no argument it returns `"Unknown address"` instead of throwing (give the parameter a default and check for a missing street).
3. Print `formatAddress({ street: "1 High St", city: "Leeds" })` and `formatAddress()`.
4. Press **Run Tests**.

## Sample input

two calls

## Expected output

```text
1 High St, Leeds, UK
Unknown address
```

## Hints

1. Destructure in the parameter list.
2. Add = {} after the pattern so no argument still works.
3. if (!street) return "Unknown address";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
