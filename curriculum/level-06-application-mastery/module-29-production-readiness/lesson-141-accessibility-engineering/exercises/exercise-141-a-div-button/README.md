# exercise-141-a: The div that pretends to be a button

Type A (explore and modify) · Lesson 141: Accessibility engineering

## Objective

See why a div is not a button, and fix it.

## Instructions

1. Predict, then run.
2. Create a real `<button>` instead of a div (same id, class, text and click handler).
3. Press **Run Tests**.

## Sample input

one control

## Expected output

```text
focusable: true | role: button
```

## Hints

1. Which element is focusable and announced as a button by default?
2. Only the createElement argument needs to change.
3. document.createElement("button")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
