# exercise-058-a: The row also opens

Type A (explore and modify) · Lesson 58: Event bubbling and capturing

## Objective

Stop a click from reaching the row.

## Instructions

1. Predict, then run.
2. Make clicking Archive archive without opening the row.
3. Press **Run Tests**.

## Sample input

click Archive

## Expected output

```text
archive
```

## Hints

1. The click bubbles from the button to the row.
2. The button's listener receives the event object.
3. Call event.stopPropagation() in the button's listener.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
