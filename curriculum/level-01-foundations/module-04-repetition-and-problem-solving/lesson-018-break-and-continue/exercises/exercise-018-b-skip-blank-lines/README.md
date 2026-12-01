# exercise-018-b: Skip blank lines

Type B (complete the implementation) · Lesson 18: Break and continue

## Objective

Use continue as a guard clause.

## Instructions

1. At the top of the loop body, `continue` when the trimmed line is empty.
2. The output is three numbered lines.
3. Press **Run Tests**.

## Sample input

five lines, two blank

## Expected output

```text
1. milk
2. eggs
3. bread
```

## Hints

1. A line of spaces becomes "" after trim().
2. if (line.trim() === "") ...
3. if (line.trim() === "") continue;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
