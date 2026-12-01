# exercise-072-b: An alert component

Type B (complete the implementation) · Lesson 72: Reusable UI components

## Objective

Build a component with options and defaults.

## Instructions

1. Complete `Alert(message, options)`.
2. It returns a div with class `alert <tone>`, `role="status"`, the message text, and a Dismiss button (when dismissible) that removes the alert.
3. Press **Run Tests**.

## Sample input

two alerts, dismiss one

## Expected output

```text
1 alert info
```

## Hints

1. div.className = "alert " + tone;
2. div.setAttribute("role", "status");
3. button.addEventListener("click", () => div.remove());

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
