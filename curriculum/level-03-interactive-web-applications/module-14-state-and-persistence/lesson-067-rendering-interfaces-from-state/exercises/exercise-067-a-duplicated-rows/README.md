# exercise-067-a: Rows appear twice

Type A (explore and modify) · Lesson 67: Rendering interfaces from state

## Objective

Replace children instead of appending.

## Instructions

1. Predict, then run.
2. Make render replace the old items so the list always shows exactly the state.
3. Press **Run Tests**.

## Sample input

two renders

## Expected output

```text
3
```

## Hints

1. render must remove what is there first.
2. replaceChildren swaps everything at once.
3. list.replaceChildren(...state.names.map(...))

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
