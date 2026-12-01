# exercise-031-b: Receipt lines

Type B (complete the implementation) · Lesson 31: forEach and iteration

## Objective

Use forEach with the index to print and total.

## Instructions

1. Call `lines.forEach((line, i) => { ... })`.
2. Print each line with its number and a 2-decimal price, and add the price to `total`.
3. Press **Run Tests**.

## Sample input

two lines

## Expected output

```text
1. Soup $6.00
2. Bread $2.50
Total $8.50
```

## Hints

1. i starts at 0.
2. Use line.price.toFixed(2).
3. console.log(`${i + 1}. ${line.name} $${line.price.toFixed(2)}`); total += line.price;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
