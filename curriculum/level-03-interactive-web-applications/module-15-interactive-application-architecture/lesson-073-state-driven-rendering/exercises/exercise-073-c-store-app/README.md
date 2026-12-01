# exercise-073-c: A store-driven shopping list

Type C (build independently) · Lesson 73: State-driven rendering

## Objective

Wire a reducer, a store and two views.

## Instructions

1. Write the reducer and `createStore`, subscribe two views (`#list` and `#summary`), and make the form dispatch `add` on submit (preventDefault).
2. Submit `Milk`, `  ` and `Eggs`, dispatch a remove of index 0, then log `#list` text and `#summary` text.
3. Press **Run Tests**.

## Sample input

Milk, blank, Eggs, remove first

## Expected output

```text
Eggs 1 items
```

## Hints

1. case "add": { const t = action.text.trim(); return t ? { items: [...s.items, t] } : s; }
2. case "remove": return { items: s.items.filter((_, i) => i !== action.index) };
3. Keep the store in a variable named store.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
