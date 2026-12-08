# exercise-135-c: A resilient call helper

Type C (build independently) · Lesson 135: Error boundaries and failure recovery

## Objective

Combine a timeout, limited retries for transient errors and a fallback in one helper.

## Instructions

1. Write `resilientCall`.
2. Clear each timeout timer when the attempt settles.
3. Press **Run Tests**.

## Sample input

four calls

## Expected output

```text
{value: "data", attempts: 3, fallback: false}
{value: [], attempts: 2, fallback: true}
{value: "cached", attempts: 1, fallback: true}
rejected: 400
```

## Hints

1. Write a withTimeout(promise, ms) helper using Promise.race and clearTimeout in finally.
2. Loop i from 1 to attempts; break out on non-transient errors.
3. After the loop, use the fallback or throw the last error.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
