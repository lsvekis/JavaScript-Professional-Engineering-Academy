# exercise-119-a: Make randomness testable

Type A (explore and modify) · Lesson 119: Mocking and test fixtures

## Objective

Inject the random generator so a test can choose the outcome.

## Instructions

1. Predict, then run.
2. Give rollDice a parameter `random = Math.random` and use it.
3. Call it with `() => 0.99` so the first roll is 6.
4. Press **Run Tests**.

## Sample input

random = () => 0.99

## Expected output

```text
in range
first roll: 6
```

## Hints

1. What does the function depend on?
2. Pass it in with a default.
3. function rollDice(random = Math.random) { return Math.floor(random() * 6) + 1; }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
