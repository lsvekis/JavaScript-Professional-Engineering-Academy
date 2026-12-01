# exercise-028-b: Find the order

Type B (complete the implementation) · Lesson 28: Searching and sorting arrays

## Objective

Use find with an object property.

## Instructions

1. Use `find` to get the order whose id is "B7" and store it in `order`.
2. Print `B7 total: 55`.
3. Press **Run Tests**.

## Sample input

three orders

## Expected output

```text
B7 total: 55
```

## Hints

1. find takes a function that receives one order.
2. Return true when order.id is "B7".
3. const order = orders.find((o) => o.id === "B7");

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
