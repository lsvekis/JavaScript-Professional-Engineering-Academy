# exercise-013-c: Cinema ticket pricing

Type C (build independently) · Lesson 13: If, else if and else

## Objective

Design a decision chain from a pricing table.

## Instructions

1. Compute `price` with an if / else if / else chain, then apply the Tuesday reduction with a separate if.
2. Print `Ticket: 5` for the given values.
3. Press **Run Tests**.

## Sample input

age 67, Tuesday

## Expected output

```text
Ticket: 5
```

## Hints

1. First choose the base price by age, then adjust it.
2. Use let price so the Tuesday rule can change it.
3. if (isTuesday) {
  price -= 2;
}

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
