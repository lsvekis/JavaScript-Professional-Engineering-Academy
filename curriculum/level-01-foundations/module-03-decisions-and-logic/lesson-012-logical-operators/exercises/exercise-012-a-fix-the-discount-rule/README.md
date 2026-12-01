# exercise-012-a: Fix the discount rule

Type A (explore and modify) · Lesson 12: Logical operators

## Objective

Use parentheses to make a mixed rule correct.

## Instructions

1. Predict, then run.
2. Add parentheses so the code matches the rule: `(isStudent || isSenior) && isWeekday`.
3. Then set `isStudent = true` and keep `isWeekday = false`: the output must still be `Discount: false`.
4. Press **Run Tests**.

## Sample input

student true, senior true, weekday false

## Expected output

```text
Discount: false
```

## Hints

1. Without parentheses, && is applied before ||.
2. A student on a weekend must not get the discount.
3. const discount = (isStudent || isSenior) && isWeekday;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
