# exercise-023-b: Grade letter

Type B (complete the implementation) · Lesson 23: Return values

## Objective

Write a function with early returns.

## Instructions

1. Use `if` statements with `return` from the highest band down.
2. Expected: `A B C F`.
3. Press **Run Tests**.

## Sample input

95, 84, 70, 52

## Expected output

```text
A B C F
```

## Hints

1. Check 90 first.
2. Each band returns immediately, so no else is needed.
3. if (score >= 90) return "A"; if (score >= 80) return "B"; ...

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
