# exercise-132-a: The missing strategy

Type A (explore and modify) · Lesson 132: Strategy and factory patterns

## Objective

Predict the error from an unknown strategy name and add a clear message.

## Instructions

1. Predict, then run.
2. Make taxFor throw `new Error("No tax rule for fr")` (using the country) when the strategy is missing, and print e.message in the catch.
3. Press **Run Tests**.

## Sample input

an unknown country

## Expected output

```text
No tax rule for fr
```

## Hints

1. Look the strategy up first and check it.
2. if (!rule) throw new Error(...)
3. console.log(e.message) in the catch.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
