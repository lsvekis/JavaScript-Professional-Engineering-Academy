# exercise-095-c: Refactor a sales report

Type C (build independently) · Lesson 95: Refactoring and separation of concerns

## Objective

Split a tangled function into tested parts without changing its output.

## Instructions

1. Replace `report` with the three pure functions and a thin `report`.
2. Keep the output identical (run the starter first and note it).
3. Press **Run Tests**.

## Sample input

five sales

## Expected output

```text
1. Ada: $1500 (bonus)
2. Cy: $1500 (bonus)
3. Ben: $1000 (bonus)
```

## Hints

1. Ties keep their original order because sort is stable: Ada was totalled before Cy, so Ada stays first.
2. totalsByRep can use reduce into an object; rankReps sorts Object.entries by total descending.
3. formatRank(i, rep, total) => `${i + 1}. ${rep}: $${total}` + (total >= 1000 ? " (bonus)" : "")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
