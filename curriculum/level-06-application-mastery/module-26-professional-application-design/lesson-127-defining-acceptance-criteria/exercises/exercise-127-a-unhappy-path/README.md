# exercise-127-a: Add the unhappy path

Type A (explore and modify) · Lesson 127: Defining acceptance criteria

## Objective

Add an acceptance test for invalid input and make the code satisfy it.

## Instructions

1. Predict, then run.
2. Change bookClass so more than 7 days ahead returns the message and does not book.
3. Press **Run Tests**.

## Sample input

3 and 8 days ahead

## Expected output

```text
✓ Given a class 3 days ahead, when I book, then it is booked
✓ Given a class 8 days ahead, when I book, then I am told the limit
2 passed, 0 failed
```

## Hints

1. Which scenario fails?
2. Check daysAhead before changing anything.
3. if (daysAhead > 7) return "You can book up to 7 days ahead";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
