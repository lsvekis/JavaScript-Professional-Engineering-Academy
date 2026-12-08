# exercise-095-a: The refactor changed the result

Type A (explore and modify) · Lesson 95: Refactoring and separation of concerns

## Objective

Keep behaviour identical while refactoring.

## Instructions

1. Predict, then run.
2. Fix the refactored `grade` so it matches `gradeOld` for every score (keep the table approach).
3. Press **Run Tests**.

## Sample input

five scores

## Expected output

```text
A B C F A
same: true
```

## Hints

1. Which band is checked first?
2. The first matching band wins, so order matters.
3. List the bands from highest minimum to lowest.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
