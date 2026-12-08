# exercise-124-c: Instrument a function

Type C (build independently) · Lesson 124: Measuring JavaScript performance

## Objective

Wrap any function so its calls are timed and summarised.

## Instructions

1. Write `timed(name, fn, clock)`.
2. If fn returns a promise, record the time when it settles.
3. Press **Run Tests**.

## Sample input

three sync calls and one async call

## Expected output

```text
6 4 9
{"name":"add","calls":3,"median":5,"max":9}
7 {"name":"fetchUser","calls":1,"median":40,"max":40}
```

## Hints

1. const start = clock(); const result = fn(...args);
2. if (result && typeof result.then === "function") return result.finally(() => record(clock() - start));
3. Attach stats as a property of the wrapper function.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
