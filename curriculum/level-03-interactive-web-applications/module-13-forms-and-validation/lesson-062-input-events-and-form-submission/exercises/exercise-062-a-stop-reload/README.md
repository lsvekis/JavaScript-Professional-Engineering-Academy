# exercise-062-a: The form reloads the page

Type A (explore and modify) · Lesson 62: Input events and form submission

## Objective

Cancel the default submission.

## Instructions

1. Predict, then run.
2. Cancel the browser's default submission inside the listener.
3. Press **Run Tests**.

## Sample input

submit

## Expected output

```text
Signed in as ada
```

## Hints

1. The listener receives an event object.
2. Which method cancels a default action?
3. event.preventDefault();

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
