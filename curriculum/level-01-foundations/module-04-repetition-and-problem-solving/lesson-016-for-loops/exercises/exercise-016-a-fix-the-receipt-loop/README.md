# exercise-016-a: Fix the receipt loop

Type A (explore and modify) · Lesson 16: For loops

## Objective

Correct a loop boundary so every item prints exactly once.

## Instructions

1. Predict, then run.
2. Change the condition so the loop prints exactly three lines.
3. Press **Run Tests**.

## Sample input

three items

## Expected output

```text
- Apples
- Bread
- Milk
```

## Hints

1. The last valid index is length - 1.
2. The loop must stop before i reaches items.length.
3. for (let i = 0; i < items.length; i++)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
