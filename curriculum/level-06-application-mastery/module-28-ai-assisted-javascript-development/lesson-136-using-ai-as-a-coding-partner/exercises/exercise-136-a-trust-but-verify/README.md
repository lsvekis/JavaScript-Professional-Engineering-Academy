# exercise-136-a: Trust, but verify

Type A (explore and modify) · Lesson 136: Using AI as a coding partner

## Objective

Test an assistant's suggested function before using it.

## Instructions

1. Predict, then run.
2. Fix isWeekend so Saturday (6) and Sunday (0) are weekends.
3. Press **Run Tests**.

## Sample input

a Sunday

## Expected output

```text
true
```

## Hints

1. What does getDay() return for Sunday?
2. Days are numbered 0 (Sunday) to 6 (Saturday).
3. date.getDay() === 0 || date.getDay() === 6

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
