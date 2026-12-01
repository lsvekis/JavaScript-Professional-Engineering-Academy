# exercise-011-a: Check the verification code

Type A (explore and modify) · Lesson 11: Comparison operators

## Objective

Convert typed text before a strict comparison.

## Instructions

1. Predict, then run.
2. Fix the comparison by converting `typedCode` with `Number()`. Keep `===`.
3. The output must be `Correct: true`.
4. Press **Run Tests**.

## Sample input

typed "4821"

## Expected output

```text
Correct: true
```

## Hints

1. === checks the type as well as the value.
2. Make both sides numbers.
3. const isCorrect = Number(typedCode) === sentCode;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
