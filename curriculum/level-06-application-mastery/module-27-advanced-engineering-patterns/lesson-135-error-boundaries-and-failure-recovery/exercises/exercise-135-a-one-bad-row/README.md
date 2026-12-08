# exercise-135-a: One bad row stops the import

Type A (explore and modify) · Lesson 135: Error boundaries and failure recovery

## Objective

Move the try/catch so one bad record does not stop the rest.

## Instructions

1. Predict, then run.
2. Put the try/catch inside the loop and print `skipped line <n>` (1-based) for each bad line.
3. Press **Run Tests**.

## Sample input

three lines

## Expected output

```text
skipped line 2
["Ada", "Sam"]
```

## Hints

1. The boundary should be around one line, not the whole loop.
2. Use lines.forEach((line, i) => ...) to know the number.
3. console.log("skipped line " + (i + 1))

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
