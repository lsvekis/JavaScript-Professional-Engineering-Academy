# exercise-014-c: Cart badge text

Type C (build independently) · Lesson 14: Switch statements and conditional expressions

## Objective

Use ternaries for small two-way choices.

## Instructions

1. Create `badge`: `"1 item"` when count is 1, otherwise `"N items"` (use a ternary inside a template literal).
2. Create `totalLabel`: `"Free"` when total is 0, otherwise `"$"` + total.
3. Print `1 item | Free`.
4. Press **Run Tests**.

## Sample input

count 1, total 0

## Expected output

```text
1 item | Free
```

## Hints

1. condition ? a : b gives one of two values.
2. `${count} ${count === 1 ? "item" : "items"}`
3. const totalLabel = total === 0 ? "Free" : "$" + total;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
