# exercise-125-a: Look up with a Map

Type A (explore and modify) · Lesson 125: Profiling, optimization and memory management

## Objective

Replace a repeated array search with a Map lookup.

## Instructions

1. Predict, then run.
2. Build a Map from id to product once, then look each id up with get (count one comparison per lookup).
3. Press **Run Tests**.

## Sample input

2,000 orders

## Expected output

```text
total: 49000
comparisons under 5000: true
```

## Hints

1. How many times does find scan the list?
2. Build the Map once, before the loop.
3. const byId = new Map(products.map((p) => [p.id, p])); ... comparisons++; byId.get(id).price

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
