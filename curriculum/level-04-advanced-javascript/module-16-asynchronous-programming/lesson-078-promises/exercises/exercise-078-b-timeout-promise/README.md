# exercise-078-b: A promise with a time limit

Type B (complete the implementation) · Lesson 78: Promises

## Objective

Create promises that resolve or reject.

## Instructions

1. Complete `wait(ms)` and `withTimeout(promise, ms)`.
2. `withTimeout` can use `Promise.race` with a promise that rejects after `ms`.
3. Press **Run Tests**.

## Sample input

fast 10 ms, slow 80 ms

## Expected output

```text
fast
Timed out after 30 ms
```

## Hints

1. return new Promise((resolve) => setTimeout(resolve, ms));
2. const timer = new Promise((_, reject) => setTimeout(() => reject(new Error(...)), ms));
3. return Promise.race([promise, timer]);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
