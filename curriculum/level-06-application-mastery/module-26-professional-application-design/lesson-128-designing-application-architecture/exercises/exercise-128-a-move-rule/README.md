# exercise-128-a: Move the rule out of the UI

Type A (explore and modify) · Lesson 128: Designing application architecture

## Objective

Move a business rule from a UI handler into a domain function that can be tested alone.

## Instructions

1. Predict, then run.
2. Write `canBook(daysAhead)` returning true for 7 or fewer days.
3. Use it inside onBookClick.
4. Press **Run Tests**.

## Sample input

9 days ahead

## Expected output

```text
Too far ahead
true false
```

## Hints

1. Which part is a business rule?
2. A pure function of the number of days.
3. const canBook = (daysAhead) => daysAhead <= 7;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
