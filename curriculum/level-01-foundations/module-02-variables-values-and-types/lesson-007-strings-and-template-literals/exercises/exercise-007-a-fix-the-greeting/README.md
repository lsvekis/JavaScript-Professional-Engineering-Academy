# exercise-007-a: Fix the greeting

Type A (explore and modify) · Lesson 7: Strings and template literals

## Objective

Turn a + chain into a template literal and fix the missing spaces.

## Instructions

1. Predict, then run.
2. Rewrite the message as a template literal.
3. It must print exactly `Welcome back, Sam! You have 120 points.`
4. Press **Run Tests**.

## Sample input

firstName Sam, points 120

## Expected output

```text
Welcome back, Sam! You have 120 points.
```

## Hints

1. A template literal uses backticks and `${ }` for each value.
2. Write the whole sentence once, with ${firstName} and ${points} where the values go.
3. console.log(`Welcome back, ${firstName}! You have ...`);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
