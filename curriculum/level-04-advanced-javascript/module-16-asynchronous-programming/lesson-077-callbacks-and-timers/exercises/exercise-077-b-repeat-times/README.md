# exercise-077-b: Repeat a callback n times

Type B (complete the implementation) · Lesson 77: Callbacks and timers

## Objective

Write a reusable timer helper that takes a callback.

## Instructions

1. Complete `repeat(fn, times, ms, done)` with setInterval.
2. It calls `fn(1)`, `fn(2)` ... `fn(times)` and then `done()`, and stops the interval.
3. Press **Run Tests**.

## Sample input

times = 3

## Expected output

```text
step 1
step 2
step 3
finished
```

## Hints

1. let i = 0; const id = setInterval(() => { ... }, ms);
2. i++; fn(i); if (i === times) { clearInterval(id); done(); }
3. Use clearInterval before calling done.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
