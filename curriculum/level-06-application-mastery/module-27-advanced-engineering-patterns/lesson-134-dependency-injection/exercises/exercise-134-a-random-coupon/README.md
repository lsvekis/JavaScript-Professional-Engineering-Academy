# exercise-134-a: The untestable coupon

Type A (explore and modify) · Lesson 134: Dependency injection

## Objective

Inject randomness so a test can predict the result.

## Instructions

1. Predict, then run.
2. Pass a fake random function that returns 0.5, and print the coupon itself.
3. Press **Run Tests**.

## Sample input

random = 0.5

## Expected output

```text
SPRING-5500
```

## Hints

1. makeCoupon already accepts random.
2. makeCoupon("SPRING", () => 0.5)
3. 0.5 * 9000 + 1000 = 5500.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
