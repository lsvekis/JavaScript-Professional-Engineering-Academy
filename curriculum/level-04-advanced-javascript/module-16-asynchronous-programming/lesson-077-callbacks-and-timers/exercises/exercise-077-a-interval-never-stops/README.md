# exercise-077-a: The poll never stops

Type A (explore and modify) · Lesson 77: Callbacks and timers

## Objective

Stop an interval at the right time.

## Instructions

1. Predict, then run.
2. Stop the interval after exactly 3 checks.
3. Press **Run Tests**.

## Sample input

None

## Expected output

```text
checking messages (1)
checking messages (2)
checking messages (3)
```

## Hints

1. Where should the condition be checked?
2. Inside the callback, after checks++.
3. if (checks === 3) clearInterval(id);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
