# exercise-040-b: Derive the totals

Type B (complete the implementation) · Lesson 40: Modeling real-world information

## Objective

Replace stored totals with functions.

## Instructions

1. Write `lineTotal(line)` and `cartTotal(cart)`.
2. Print `cartTotal(cart)` (10), then set `cart.lines[0].qty = 3` and print it again (13).
3. Press **Run Tests**.

## Sample input

two lines

## Expected output

```text
10
13
```

## Hints

1. lineTotal = qty × unit.
2. cartTotal adds lineTotal for every line.
3. cart.lines.reduce((s, l) => s + lineTotal(l), 0)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
