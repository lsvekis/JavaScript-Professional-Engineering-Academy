# exercise-079-c: An order summary from three requests

Type C (build independently) · Lesson 79: Async and await

## Objective

Combine parallel requests with await.

## Instructions

1. Write `orderSummary(ids)` as an async function.
2. Fetch all products in parallel with `Promise.all` and `map`.
3. Return `<count> items, $<total>` with two decimals, print it for `[1, 2, 5]`, and press **Run Tests**.

## Sample input

[1, 2, 5]

## Expected output

```text
3 items, $39.24
```

## Hints

1. const products = await Promise.all(ids.map(async (id) => (await fetch(url + id)).json()));
2. const total = products.reduce((s, p) => s + p.price, 0);
3. return products.length + " items, $" + total.toFixed(2);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
