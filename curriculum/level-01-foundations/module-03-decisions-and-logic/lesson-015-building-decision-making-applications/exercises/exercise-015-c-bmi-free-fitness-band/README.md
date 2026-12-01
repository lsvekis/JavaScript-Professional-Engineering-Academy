# exercise-015-c: Delivery time estimator

Type C (build independently) · Lesson 15: Building decision-making applications

## Objective

Turn a requirements list into a tested decision program.

## Instructions

1. Compute `days` following the requirements and print `Delivery in 1 day` or `Delivery in N days`, or the invalid message.
2. For 80 km express the output is `Delivery in 1 day`.
3. Press **Run Tests**.

## Sample input

80 km, express

## Expected output

```text
Delivery in 1 day
```

## Hints

1. Validate the distance first.
2. Choose the base days with an else if chain, then apply express with Math.max(1, days - 1).
3. const label = days === 1 ? "day" : "days";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
