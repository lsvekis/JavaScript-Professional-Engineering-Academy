# exercise-057-a: Which button was clicked?

Type A (explore and modify) · Lesson 57: Event objects

## Objective

Use currentTarget instead of a shared variable.

## Instructions

1. Predict, then run.
2. Make the handler read the size of the button that was actually clicked.
3. Press **Run Tests**.

## Sample input

click Large

## Expected output

```text
Size: L
```

## Hints

1. The listener receives an event object.
2. event.currentTarget is the button whose listener is running.
3. chosen = event.currentTarget.dataset.size;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
