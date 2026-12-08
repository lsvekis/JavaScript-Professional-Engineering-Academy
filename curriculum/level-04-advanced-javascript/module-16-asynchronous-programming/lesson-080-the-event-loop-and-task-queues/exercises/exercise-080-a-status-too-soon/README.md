# exercise-080-a: Status checked before the promise

Type A (explore and modify) · Lesson 80: The event loop and task queues

## Objective

Wait for a microtask before reading the result.

## Instructions

1. Predict, then run.
2. Make the program print `status: ok` by reading status after the promise has settled (await it, or log inside then).
3. Press **Run Tests**.

## Sample input

None

## Expected output

```text
status: ok
```

## Hints

1. When does the then callback run?
2. After all synchronous code.
3. await the promise before logging.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
