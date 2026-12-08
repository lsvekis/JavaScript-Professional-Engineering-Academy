# exercise-104-a: The merged file still has conflict markers

Type A (explore and modify) · Lesson 104: GitHub repositories and collaboration

## Objective

Resolve a conflict completely.

## Instructions

1. Predict, then run.
2. Remove the marker lines as well, keeping SHIPPING = 7.
3. Press **Run Tests**.

## Sample input

a conflicted file

## Expected output

```text
const TAX = 0.13; const SHIPPING = 7; const CURRENCY = 'CAD';
```

## Hints

1. What else must go besides the losing line?
2. Every <<<<<<<, ======= and >>>>>>> line.
3. Filter out lines matching the marker pattern too.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
