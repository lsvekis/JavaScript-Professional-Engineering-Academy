# exercise-066-c: A store with unsubscribe

Type C (build independently) · Lesson 66: Understanding application state

## Objective

Build a small store.

## Instructions

1. Write `createStore(initial)` with `get()`, `update(fn)` and `subscribe(listener)`; `subscribe` returns an unsubscribe function.
2. Create a store `{ n: 0 }`, subscribe a listener that logs `n`, update twice (+1 each), unsubscribe, update once more, then log `store.get().n`.
3. Press **Run Tests**.

## Sample input

three updates, unsubscribe after two

## Expected output

```text
1
2
3
```

## Hints

1. Keep listeners in a Set or array.
2. return () => listeners.delete(listener);
3. update: state = fn(state); then call each listener.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
