# exercise-085-b: Decide what to retry

Type B (complete the implementation) · Lesson 85: Network failures, cancellation and retries

## Objective

Classify failures as temporary or permanent.

## Instructions

1. Complete `shouldRetry(outcome, method)`.
2. Return true only for temporary failures (network error, 408, 429, 500 to 599) of idempotent methods (GET, PUT, DELETE).
3. Press **Run Tests**.

## Sample input

three outcomes

## Expected output

```text
true false false
```

## Hints

1. const idempotent = ["GET", "PUT", "DELETE"].includes(method.toUpperCase());
2. const temporary = outcome.networkError || [408, 429].includes(outcome.status) || outcome.status >= 500;
3. return idempotent && temporary;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
