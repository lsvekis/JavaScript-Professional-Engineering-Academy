# exercise-048-a: Fix the shared counter

Type A (explore and modify) · Lesson 48: Closures

## Objective

Move state into the factory so each counter is separate.

## Instructions

1. Predict, then run.
2. Make each counter keep its own count so it prints `3 1`.
3. Press **Run Tests**.

## Sample input

two counters

## Expected output

```text
3 1
```

## Hints

1. How many count variables are there?
2. Each factory call should create one.
3. Move let count = 0 inside makeCounter.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
