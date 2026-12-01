# exercise-018-c: Fill the cart within budget

Type C (build independently) · Lesson 18: Break and continue

## Objective

Combine continue and break in one loop.

## Instructions

1. Loop over items in order. Skip items that are not in stock (`continue`).
2. Stop the whole loop (`break`) at the first item that would take the total over BUDGET.
3. Collect the names you add in an array `added` and print `Added: Lamp, Chair (total 70)`.
4. Press **Run Tests**.

## Sample input

five items, budget 100

## Expected output

```text
Added: Lamp, Chair (total 70)
```

## Hints

1. Start with let total = 0 and const added = [].
2. Check stock first, then check total + price > BUDGET.
3. if (!item.inStock) continue; if (total + item.price > BUDGET) break; added.push(item.name); total += item.price;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
