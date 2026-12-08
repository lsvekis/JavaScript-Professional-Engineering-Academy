# exercise-108-a: Keep the log history

Type A (explore and modify) · Lesson 108: Working with files and directories

## Objective

Use appendFile so earlier log lines are kept.

## Instructions

1. Predict, then run.
2. Change `log` so each message is added to the end of the file.
3. Press **Run Tests**.

## Sample input

three messages

## Expected output

```text
["started", "user signed in", "stopped"]
```

## Hints

1. Which fs function adds instead of replacing?
2. appendFile creates the file if needed.
3. await fs.appendFile("app.log", message + "\n");

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
