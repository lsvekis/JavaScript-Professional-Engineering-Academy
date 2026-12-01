# exercise-038-b: Shipping label from nested data

Type B (complete the implementation) · Lesson 38: Nested objects and arrays

## Objective

Read several nested values.

## Instructions

1. Print `Grace Hopper`, `1 Navy Way`, `Arlington 22201 (2 items)`.
2. Read every value from `order`.
3. Press **Run Tests**.

## Sample input

one order

## Expected output

```text
Grace Hopper
1 Navy Way
Arlington 22201 (2 items)
```

## Hints

1. The address is inside customer.
2. Store order.customer.address in a short variable.
3. const a = order.customer.address;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
