# exercise-082-c: A low-stock report

Type C (build independently) · Lesson 82: Fetch and JSON

## Objective

Load JSON and transform it into a report.

## Instructions

1. Fetch all products and write `lowStock(products)` that keeps stock under 10, sorted lowest first.
2. Print the heading and one line per product; a stock of 0 adds ` (sold out)`.
3. Press **Run Tests**.

## Sample input

6 products

## Expected output

```text
Low stock (under 10):
- Water bottle: 0 (sold out)
- Plant pot: 3
- Camping mug: 7
```

## Hints

1. const products = await (await fetch("https://api.example.com/products")).json();
2. products.filter((p) => p.stock < 10).sort((a, b) => a.stock - b.stock)
3. p.stock === 0 ? " (sold out)" : ""

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
