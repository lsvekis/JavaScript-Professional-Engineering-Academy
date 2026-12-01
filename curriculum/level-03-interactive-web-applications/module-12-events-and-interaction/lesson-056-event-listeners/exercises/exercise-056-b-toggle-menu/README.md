# exercise-056-b: Toggle a menu

Type B (complete the implementation) · Lesson 56: Event listeners

## Objective

Show and hide an element on click.

## Instructions

1. Add a click listener to the button.
2. Each click flips `menu.hidden` and sets `aria-expanded` to `"true"` when the menu is shown and `"false"` when hidden.
3. Press **Run Tests**.

## Sample input

one click

## Expected output

```text
false true
```

## Hints

1. menu.hidden = !menu.hidden flips it.
2. The menu is expanded when it is not hidden.
3. button.setAttribute("aria-expanded", String(!menu.hidden));

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
