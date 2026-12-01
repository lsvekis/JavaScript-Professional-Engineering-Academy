# exercise-031-a: Pass the function, do not call it

Type A (explore and modify) · Lesson 31: forEach and iteration

## Objective

Fix a callback passed with brackets.

## Instructions

1. Predict, then run and read the error.
2. Pass `shout` itself so the program prints GO and TEAM.
3. Press **Run Tests**.

## Sample input

["go", "team"]

## Expected output

```text
GO
TEAM
```

## Hints

1. The brackets call shout straight away.
2. forEach needs the function, not its result.
3. forEach(shout)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
