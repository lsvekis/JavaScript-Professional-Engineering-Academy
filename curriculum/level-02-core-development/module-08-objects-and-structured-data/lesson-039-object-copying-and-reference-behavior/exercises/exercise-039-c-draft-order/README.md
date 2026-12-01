# exercise-039-c: Draft order editor

Type C (build independently) · Lesson 39: Object copying and reference behavior

## Objective

Edit a deep copy and compare by content.

## Instructions

1. Write `startDraft(order)` returning a deep copy.
2. Write `setQty(draft, sku, qty)` that changes the matching line in the draft.
3. Write `hasChanges(a, b)` comparing the lines' sku and qty by content.
4. Create a draft, set M1 to 3, then print `1 3 true`: saved qty, draft qty, hasChanges.
5. Press **Run Tests**.

## Sample input

one saved order

## Expected output

```text
1 3 true
```

## Hints

1. structuredClone makes the deep copy.
2. Use find on draft.lines.
3. JSON.stringify(a.lines) !== JSON.stringify(b.lines) works for plain data in the same order.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
