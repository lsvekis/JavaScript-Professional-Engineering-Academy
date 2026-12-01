# exercise-040-a: Link by id

Type A (explore and modify) · Lesson 40: Modeling real-world information

## Objective

Look up a related record instead of using stale copied data.

## Instructions

1. Predict, then run.
2. Print the current name by finding the customer with the order's `customerId`.
3. Expected: `Ada Lovelace`.
4. Press **Run Tests**.

## Sample input

one order

## Expected output

```text
Ada Lovelace
```

## Hints

1. The copied name is out of date.
2. Use find on customers.
3. customers.find((c) => c.id === orders[0].customerId).name

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
