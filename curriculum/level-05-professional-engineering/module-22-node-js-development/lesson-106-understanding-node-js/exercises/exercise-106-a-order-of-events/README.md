# exercise-106-a: Order of events

Type A (explore and modify) · Lesson 106: Understanding Node.js

## Objective

Predict and then control when a file read finishes relative to other code.

## Instructions

1. Predict, then run.
2. Make the log wait for the file: put the code in an async function and await the read, or log inside `.then`.
3. The program should print `listening on 8080`.
4. Press **Run Tests**.

## Sample input

config.json

## Expected output

```text
listening on 8080
```

## Hints

1. When does the .then callback run?
2. Await the readFile promise before logging.
3. async function start() { const text = await fs.readFile("config.json", "utf8"); ... } start();

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
