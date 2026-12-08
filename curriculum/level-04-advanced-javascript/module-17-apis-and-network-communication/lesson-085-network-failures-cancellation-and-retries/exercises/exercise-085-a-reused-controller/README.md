# exercise-085-a: Every search after the first is cancelled

Type A (explore and modify) · Lesson 85: Network failures, cancellation and retries

## Objective

Create a fresh AbortController per request.

## Instructions

1. Predict, then run.
2. Keep cancelling the previous request, but give each request its own controller.
3. Press **Run Tests**.

## Sample input

lamp, mug

## Expected output

```text
lamp: 1 results
mug: 1 results
```

## Hints

1. Can an aborted signal be reused?
2. No. Abort the previous controller, then create a new one.
3. let current = null; current?.abort(); current = new AbortController();

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
