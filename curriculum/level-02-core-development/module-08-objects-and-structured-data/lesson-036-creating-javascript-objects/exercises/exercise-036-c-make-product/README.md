# exercise-036-c: Product factory

Type C (build independently) · Lesson 36: Creating JavaScript objects

## Objective

Create objects with a consistent shape from a function.

## Instructions

1. `createProduct` returns `{ name, price, stock, inStock }` where inStock is stock > 0. Use shorthand properties.
2. Trim the name and throw an Error "Price must be a positive number" when price is not a number above 0.
3. Print `createProduct(" Mug ", 8, 4)` and `createProduct("Jar", 5)`.
4. Press **Run Tests**.

## Sample input

two products

## Expected output

```text
{name: "Mug", price: 8, stock: 4, inStock: true}
{name: "Jar", price: 5, stock: 0, inStock: false}
```

## Hints

1. Validate first, then build the object.
2. typeof price !== "number" || price <= 0
3. return { name: name.trim(), price, stock, inStock: stock > 0 };

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
