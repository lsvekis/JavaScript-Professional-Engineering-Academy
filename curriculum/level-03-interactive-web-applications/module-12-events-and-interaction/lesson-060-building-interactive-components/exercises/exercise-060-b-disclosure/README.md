# exercise-060-b: A disclosure widget

Type B (complete the implementation) · Lesson 60: Building interactive components

## Objective

Keep state, visuals and ARIA in sync.

## Instructions

1. Complete `render()` so that `details.hidden`, `aria-expanded` and the button text follow `open`.
2. The text is `Hide details` when open and `Show details` when closed.
3. Press **Run Tests**.

## Sample input

one click

## Expected output

```text
false true Hide details
```

## Hints

1. details.hidden = !open
2. setAttribute needs a string: String(open)
3. button.textContent = open ? "Hide details" : "Show details";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
