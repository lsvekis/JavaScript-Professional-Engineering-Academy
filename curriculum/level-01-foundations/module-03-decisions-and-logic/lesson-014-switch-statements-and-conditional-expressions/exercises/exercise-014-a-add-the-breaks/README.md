# exercise-014-a: Add the missing breaks

Type A (explore and modify) · Lesson 14: Switch statements and conditional expressions

## Objective

Stop unwanted fall-through.

## Instructions

1. Predict, then run.
2. Add `break` to each case so only `Medium: 12` prints.
3. Add a `default` that prints `Unknown size`.
4. Press **Run Tests**.

## Sample input

size M

## Expected output

```text
Medium: 12
```

## Hints

1. Each case needs break as its last statement.
2. default goes at the end, after the last case.
3. case "M":
  console.log("Medium: 12");
  break;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
