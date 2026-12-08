# exercise-103-a: The fix is not in the commit

Type A (explore and modify) · Lesson 103: Git fundamentals

## Objective

Stage changes before committing.

## Instructions

1. Predict, then run.
2. Stage cart.js before committing so the output is `committed` and the status shows it clean.
3. Press **Run Tests**.

## Sample input

one change

## Expected output

```text
committed
["clean:     cart.js"]
```

## Hints

1. Which step is missing between write and commit?
2. git add.
3. repo.add("cart.js"); before the commit.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
