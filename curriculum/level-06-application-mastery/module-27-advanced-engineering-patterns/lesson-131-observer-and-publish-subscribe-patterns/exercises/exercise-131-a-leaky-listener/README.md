# exercise-131-a: The listener that never leaves

Type A (explore and modify) · Lesson 131: Observer and publish-subscribe patterns

## Objective

See why unsubscribing matters and fix it.

## Instructions

1. Predict, then run.
2. Make openPanel return the unsubscribe function, keep it for panel A and call it before opening panel B.
3. Press **Run Tests**.

## Sample input

two panels

## Expected output

```text
panel B got update
```

## Hints

1. subscribe already returns a function.
2. return subscribe(...) from openPanel.
3. const closeA = openPanel("panel A"); closeA();

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
