# exercise-098-b: Parse a CSV file

Type B (complete the implementation) · Lesson 98: File and Blob APIs

## Objective

Read a File and turn its rows into objects.

## Instructions

1. Write `parseCsvFile(file)` using `await file.text()`.
2. Number conversion: a trimmed cell that is not empty and `!isNaN(Number(cell))` becomes a number.
3. Press **Run Tests**.

## Sample input

products.csv

## Expected output

```text
[{name: "Desk lamp", price: 24.99, stock: 12}, {name: "Notebook", price: 4.5, stock: 40}]
```

## Hints

1. const lines = text.split(/\r?\n/).filter((l) => l.trim());
2. const headers = lines[0].split(",").map((h) => h.trim());
3. Object.fromEntries(headers.map((h, i) => [h, convert(cells[i])]))

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
