# exercise-074-a: Page 1 skips the first items

Type A (explore and modify) · Lesson 74: Filtering, searching and pagination

## Objective

Compute slice bounds correctly.

## Instructions

1. Predict, then run.
2. Fix `getPage` so page 1 is the first page.
3. Press **Run Tests**.

## Sample input

page 1, size 2

## Expected output

```text
a,b
```

## Hints

1. Page 1 should start at index 0.
2. start = (page - 1) * size
3. list.slice((page - 1) * size, page * size)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
