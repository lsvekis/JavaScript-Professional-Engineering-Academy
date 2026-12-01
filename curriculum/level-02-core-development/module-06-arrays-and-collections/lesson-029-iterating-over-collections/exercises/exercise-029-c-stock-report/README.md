# exercise-029-c: Low-stock report

Type C (build independently) · Lesson 29: Iterating over collections

## Objective

Iterate an array of objects and build a report.

## Instructions

1. Loop over `stock` and collect the names of items below their `min` into `low`.
2. Stop early if more than 5 low items are found (use for...of so break works).
3. Print `Reorder: Paper, Tape`.
4. Press **Run Tests**.

## Sample input

four items

## Expected output

```text
Reorder: Paper, Tape
```

## Hints

1. Compare s.qty with s.min.
2. push the item name into low.
3. if (s.qty < s.min) low.push(s.item); if (low.length > 5) break;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
