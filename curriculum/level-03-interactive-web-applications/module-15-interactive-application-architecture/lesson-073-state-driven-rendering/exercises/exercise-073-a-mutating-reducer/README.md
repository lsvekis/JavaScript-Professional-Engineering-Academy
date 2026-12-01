# exercise-073-a: The reducer changes the old state

Type A (explore and modify) · Lesson 73: State-driven rendering

## Objective

Return new state instead of mutating.

## Instructions

1. Predict, then run.
2. Make the reducer return a new array and leave the old one unchanged.
3. Press **Run Tests**.

## Sample input

["tea"] + mug

## Expected output

```text
1 2 false
```

## Hints

1. Do not call push on state.
2. Spread into a new array.
3. return [...state, action.item];

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
