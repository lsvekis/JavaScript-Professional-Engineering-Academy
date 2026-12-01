# exercise-030-a: Unique ids

Type A (explore and modify) · Lesson 30: Building collection-based applications

## Objective

Generate ids that stay unique after removals.

## Instructions

1. Predict, then run.
2. Use a `let nextId = 1` counter so ids never repeat.
3. The output must be `2,3`.
4. Press **Run Tests**.

## Sample input

add, add, remove, add

## Expected output

```text
2,3
```

## Hints

1. length changes when items are removed.
2. Keep a separate counter that only goes up.
3. id: nextId++

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
