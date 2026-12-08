# exercise-105-a: npm test says no test specified

Type A (explore and modify) · Lesson 105: npm, package.json and project dependencies

## Objective

Name scripts so npm shortcuts find them.

## Instructions

1. Predict, then run.
2. Fix package.json (the `pkg` object) so `npm test` finds the script.
3. Press **Run Tests**.

## Sample input

scripts

## Expected output

```text
running: node --test
```

## Hints

1. What name does npm test look for?
2. test, singular.
3. Rename the tests key to test.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
