# exercise-126-c: A requirements review tool

Type C (build independently) · Lesson 126: Gathering requirements

## Objective

Check a requirements list for missing fields, duplicate ids, vague words and an unrealistic Must list.

## Instructions

1. Write `review(reqs, budgetDays)`.
2. Requirements without days count as 0 for the budget.
3. Press **Run Tests**.

## Sample input

five requirements

## Expected output

```text
R4: missing days
R2: duplicate id
R2: vague wording
R5: vague wording
musts need 12 days, budget is 10
```

## Hints

1. for (const f of ["id", "text", "priority", "days"]) if (r[f] === undefined) { ...; break; }
2. Track seen ids in a Set.
3. /\b(fast|easy|simple|user-friendly)\b/i

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
