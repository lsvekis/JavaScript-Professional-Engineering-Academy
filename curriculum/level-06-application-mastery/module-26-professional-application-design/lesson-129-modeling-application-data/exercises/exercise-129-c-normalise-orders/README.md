# exercise-129-c: Normalise a flat export

Type C (build independently) · Lesson 129: Modeling application data

## Objective

Split a flat spreadsheet export into customers, products and order lines with ids.

## Instructions

1. Write `normalise(rows)` using Maps keyed by email, sku and order id.
2. Press **Run Tests**.

## Sample input

four flat rows

## Expected output

```text
{"customers":[{"id":1,"email":"ada@example.com","name":"Ada"},{"id":2,"email":"sam@example.com","name":"Sam"}],"products":[{"sku":"PEN","name":"Pen"},{"sku":"INK","name":"Ink"},{"sku":"PAD","name":"Pad"}],"orders":[{"id":"A1","customerId":1,"lines":[{"sku":"PEN","qty":2},{"sku":"INK","qty":1}]},{"id":"A2","customerId":2,"lines":[{"sku":"PEN","qty":5}]},{"id":"A3","customerId":1,"lines":[{"sku":"PAD","qty":1}]}]}
```

## Hints

1. const customers = new Map(); key: email.toLowerCase().
2. if (!orders.has(r.order)) orders.set(r.order, { id: r.order, customerId, lines: [] });
3. Return [...map.values()] for each collection.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
