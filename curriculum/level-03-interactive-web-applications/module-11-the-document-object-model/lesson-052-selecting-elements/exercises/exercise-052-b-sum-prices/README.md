# exercise-052-b: Sum the prices

Type B (complete the implementation) · Lesson 52: Selecting elements

## Objective

Collect values from every matching element.

## Instructions

1. Use querySelectorAll to read every `.price` and print `Sum: 35`.
2. Do not type the total.
3. Press **Run Tests**.

## Sample input

three prices

## Expected output

```text
Sum: 35
```

## Hints

1. querySelectorAll(".price") gives all three.
2. Convert each textContent with Number.
3. let sum = 0; document.querySelectorAll(".price").forEach((el) => sum += Number(el.textContent));

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
