# exercise-051-a: Read the last menu item

Type A (explore and modify) · Lesson 51: Understanding the DOM tree

## Objective

Use the length of children instead of a fixed index.

## Instructions

1. Predict, then run.
2. Print the last item's text without hard-coding its index, so it still works if items are added.
3. Press **Run Tests**.

## Sample input

three menu items

## Expected output

```text
Contact
```

## Hints

1. Indexes start at 0.
2. The last index is length - 1, or use lastElementChild.
3. items[items.length - 1].textContent

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
