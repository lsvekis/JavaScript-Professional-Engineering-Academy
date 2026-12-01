# exercise-055-c: Tab switcher

Type C (build independently) · Lesson 55: Updating styles, attributes and classes

## Objective

Keep classes, ARIA and hidden panels in sync.

## Instructions

1. `setTab(index)` makes tab `index` the only one with class `active` and `aria-selected="true"` (the others get `"false"`), and shows only the panel at the same index (the others get the hidden attribute).
2. Call `setTab(2)` and print the text of the visible panel.
3. Press **Run Tests**.

## Sample input

three tabs

## Expected output

```text
Delivery text
```

## Hints

1. Loop over the tabs with forEach((tab, i) => ...).
2. classList.toggle("active", i === index) sets or removes based on a condition.
3. panel.hidden = i !== index

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
