# exercise-110-a: Signal failure

Type A (explore and modify) · Lesson 110: Building command-line applications

## Objective

Set an exit code so scripts can detect an error.

## Instructions

1. Predict, then run.
2. Write the message to stderr with `console.error` and set `process.exitCode = 1`.
3. Press **Run Tests**.

## Sample input

data.xml

## Expected output

```text
Only .csv files are supported
exit code: 1
```

## Hints

1. How does a calling script know this failed?
2. Set the exit code inside the if.
3. console.error("Only .csv files are supported"); process.exitCode = 1;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
