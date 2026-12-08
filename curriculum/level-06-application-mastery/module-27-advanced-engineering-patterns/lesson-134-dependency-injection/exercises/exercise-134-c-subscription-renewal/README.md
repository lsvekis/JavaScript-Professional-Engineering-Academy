# exercise-134-c: A renewal job with injected dependencies

Type C (build independently) · Lesson 134: Dependency injection

## Objective

Write a job that depends only on injected repository, billing, mailer and clock, and test it with fakes.

## Instructions

1. Write `createRenewalJob`.
2. Do not use Date.now() or any global inside it.
3. Press **Run Tests**.

## Sample input

three subscriptions

## Expected output

```text
{renewed: 1, failed: 1}
[1] ["ada: Renewed", "sam: Payment failed: card expired"]
```

## Hints

1. Destructure all four dependencies.
2. Loop over subscriptions.dueBefore(clock()).
3. Count renewed and failed in two variables.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
