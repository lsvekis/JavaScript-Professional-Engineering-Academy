# exercise-077-c: Three dependent steps

Type C (build independently) · Lesson 77: Callbacks and timers

## Objective

Chain error-first callbacks and stop at the first error.

## Instructions

1. Write `checkout(done)` that runs the three steps in order with callbacks.
2. If any step reports an error, call `done(error)` and stop.
3. Call it and print `Failed: Card limit is $30` (the cart totals $35). Press **Run Tests**.

## Sample input

cart totals 35

## Expected output

```text
Failed: Card limit is $30
```

## Hints

1. getCart((err, cart) => { if (err) return done(err); total(cart, ...) })
2. Each level checks err first and returns done(err).
3. checkout((err, receipt) => console.log(err ? "Failed: " + err.message : "Receipt: " + receipt));

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
