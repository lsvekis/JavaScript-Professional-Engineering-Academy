# exercise-094-a: The test hits the real clock

Type A (explore and modify) · Lesson 94: Design patterns and reusable services

## Objective

Inject a dependency so the code can be tested.

## Instructions

1. Predict, then run.
2. Make `createGreeter({ now })` use the injected `now` function (default: `() => new Date()`) so the output is always `Good morning, Ada`.
3. Press **Run Tests**.

## Sample input

9 AM

## Expected output

```text
Good morning, Ada
```

## Hints

1. Accept an options object in createGreeter.
2. function createGreeter({ now = () => new Date() } = {})
3. Use now().getHours().

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
