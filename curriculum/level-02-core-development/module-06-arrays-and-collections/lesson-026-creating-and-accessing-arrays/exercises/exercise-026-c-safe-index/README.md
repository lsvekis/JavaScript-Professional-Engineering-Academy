# exercise-026-c: Safe element lookup

Type C (build independently) · Lesson 26: Creating and accessing arrays

## Objective

Validate an index before reading.

## Instructions

1. Write `itemAt(list, index)` that returns the element, or `"No item"` when the index is not a whole number from 0 to length - 1.
2. Print `itemAt(products, 1)`, `itemAt(products, 3)` and `itemAt(products, -1)`.
3. Expected: `Rug`, `No item`, `No item`.
4. Press **Run Tests**.

## Sample input

indexes 1, 3, -1

## Expected output

```text
Rug
No item
No item
```

## Hints

1. Three conditions: whole number, at least 0, below length.
2. Number.isInteger(index) checks for a whole number.
3. if (!Number.isInteger(index) || index < 0 || index >= list.length) return "No item";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
