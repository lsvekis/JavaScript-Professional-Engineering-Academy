# exercise-073-b: A counter reducer

Type B (complete the implementation) · Lesson 73: State-driven rendering

## Objective

Write a reducer with several actions.

## Instructions

1. Complete the `counter` reducer as described.
2. It must be pure: no DOM, no outside variables.
3. Press **Run Tests**.

## Sample input

inc, inc 5, dec, dec, reset, dec

## Expected output

```text
1 6 5 4 0 0
```

## Hints

1. switch (action.type) { ... }
2. case "inc": return state + (action.by ?? 1);
3. case "dec": return Math.max(0, state - 1);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
