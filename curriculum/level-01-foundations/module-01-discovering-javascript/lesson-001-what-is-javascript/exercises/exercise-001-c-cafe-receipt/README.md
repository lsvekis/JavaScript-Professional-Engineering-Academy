# exercise-001-c: Print a café receipt

Type C (build independently) · Lesson 1: What JavaScript is and where it runs

## Objective

Write a complete small program from a description.

## Instructions

1. Print exactly three lines: `Coffee: 4`, `Muffin: 3` and `Total: 7`.
2. The total must be worked out by JavaScript with `+`, not typed as 7.
3. You may store the prices in constants first if you like.
4. Press **Run Tests**. Any program that produces the right output and calculates the total passes.

## Sample input

Coffee 4, muffin 3

## Expected output

```text
Coffee: 4
Muffin: 3
Total: 7
```

## Hints

1. You need three console.log calls, one per line of the receipt.
2. Print text and a number together with a comma: console.log("Coffee:", 4).
3. console.log("Coffee:", 4);
console.log("Muffin:", 3);
console.log("Total:", ... + ...);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
