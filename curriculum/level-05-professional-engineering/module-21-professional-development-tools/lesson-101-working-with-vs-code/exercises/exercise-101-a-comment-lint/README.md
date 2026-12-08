# exercise-101-a: The linter flags comments

Type A (explore and modify) · Lesson 101: Working with VS Code

## Objective

Make a lint rule ignore commented-out lines.

## Instructions

1. Predict, then run.
2. Skip lines whose trimmed text starts with `//`, so only line 3 is reported.
3. Press **Run Tests**.

## Sample input

four lines

## Expected output

```text
console.log on lines: [3]
```

## Hints

1. Which lines are comments?
2. A comment line starts with // after any spaces.
3. if (line.trim().startsWith("//")) return;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
