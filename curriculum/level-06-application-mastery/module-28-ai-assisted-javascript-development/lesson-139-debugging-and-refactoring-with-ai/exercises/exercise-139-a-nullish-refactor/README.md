# exercise-139-a: A refactor that changed behaviour

Type A (explore and modify) · Lesson 139: Debugging and refactoring with AI

## Objective

Spot the difference between || and ?? in a suggested refactor.

## Instructions

1. Predict, then run.
2. The team decides to keep the old behaviour. Change newDiscount so both print 10 for 0 and match for every input.
3. Press **Run Tests**.

## Sample input

0

## Expected output

```text
10 10
```

## Hints

1. Which operator did the old code use?
2. Keep || for this behaviour.
3. const newDiscount = (d) => d || 10;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
