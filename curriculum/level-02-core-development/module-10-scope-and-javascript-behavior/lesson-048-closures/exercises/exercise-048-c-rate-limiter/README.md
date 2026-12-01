# exercise-048-c: Attempt limiter

Type C (build independently) · Lesson 48: Closures

## Objective

Keep private state in a closure.

## Instructions

1. `createLimiter(max)` returns an object with `try()` and `remaining()`.
2. `try()` returns `"ok"` and uses one attempt while attempts remain, then returns `"locked"`. `remaining()` returns attempts left.
3. The attempt count must not be a property of the returned object.
4. Print three calls of `try()` on `createLimiter(2)`, then `remaining()`.
5. Press **Run Tests**.

## Sample input

max 2

## Expected output

```text
ok
ok
locked
0
```

## Hints

1. Store used attempts in a let inside createLimiter.
2. try compares used with max.
3. remaining: () => max - used

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
