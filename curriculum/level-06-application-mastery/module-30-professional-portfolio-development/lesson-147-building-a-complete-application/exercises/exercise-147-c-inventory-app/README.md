# exercise-147-c: A small inventory application

Type C (build independently) · Lesson 147: Building a complete application

## Objective

Combine validation, a service with rules, an event log and a summary view into one working app.

## Instructions

1. Write `createInventory()`.
2. Press **Run Tests**.

## Sample input

a short session

## Expected output

```text
Added MAT-001 Invalid SKU mat-2 Added BLK-002 Duplicate SKU MAT-001
MAT-001 now 3 Not enough stock (3) Reason required BLK-002 now 7
2 items, 10 units, low stock: MAT-001
["+12 initial", "-9 sold"]
```

## Hints

1. Keep items in a Map and a log array of { sku, delta, reason }.
2. Format deltas with (d > 0 ? "+" : "") + d.
3. Validate in the order the comments list.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
