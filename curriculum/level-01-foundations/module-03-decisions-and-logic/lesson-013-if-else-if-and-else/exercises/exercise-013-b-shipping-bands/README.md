# exercise-013-b: Shipping cost bands

Type B (complete the implementation) · Lesson 13: If, else if and else

## Objective

Complete an else if chain in the right order.

## Instructions

1. Write an if / else if / else chain that sets `shipping`.
2. Start with the highest threshold.
3. For a total of 65 the output must be `Shipping: 4.99`.
4. Press **Run Tests**.

## Sample input

total 65

## Expected output

```text
Shipping: 4.99
```

## Hints

1. Three bands means if, else if, else.
2. Check >= 100 first, then >= 50.
3. if (total >= 100) {
  shipping = 0;
} else if (total >= 50) {
  shipping = 4.99;
} else { ... }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
