# exercise-131-b: Subscribe once

Type B (complete the implementation) · Lesson 131: Observer and publish-subscribe patterns

## Objective

Add a once method to an event bus.

## Instructions

1. Write `once`. It should return an unsubscribe function too.
2. Press **Run Tests**.

## Sample input

two ready events

## Expected output

```text
first ready: 1
ready: 1
ready: 2
```

## Hints

1. Wrap fn in another function.
2. The wrapper unsubscribes itself, then calls fn.
3. const off = on(name, (p) => { off(); fn(p); }); return off;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
