# exercise-017-a: Make the countdown stop

Type A (explore and modify) · Lesson 17: While and do-while loops

## Objective

Change the state a while condition depends on.

## Instructions

1. Predict, then run. The academy stops the runaway loop.
2. Fix the line so seconds actually decreases.
3. Output: 3, 2, 1, Go!
4. Press **Run Tests**.

## Sample input

seconds = 3

## Expected output

```text
3
2
1
Go!
```

## Hints

1. Is seconds ever assigned a new value?
2. An expression on its own does not change a variable.
3. seconds--; or seconds = seconds - 1;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
