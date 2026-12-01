# exercise-059-b: Delegated delete buttons

Type B (complete the implementation) · Lesson 59: Event delegation

## Objective

Remove items with one listener.

## Instructions

1. Add **one** click listener to `#tags`.
2. When the click is on a `.del` button, remove the li that contains it; ignore other clicks.
3. Press **Run Tests**.

## Sample input

click the first x

## Expected output

```text
2 html
```

## Hints

1. event.target.closest(".del") is null for clicks elsewhere.
2. button.closest("li").remove()
3. Return early when there is no button.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
