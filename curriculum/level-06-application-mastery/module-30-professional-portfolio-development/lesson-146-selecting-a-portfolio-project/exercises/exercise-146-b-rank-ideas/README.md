# exercise-146-b: Rank project ideas

Type B (complete the implementation) · Lesson 146: Selecting a portfolio project

## Objective

Write a weighted ranking function with a feasibility veto.

## Instructions

1. Write `rank(ideas, weights)`.
2. Press **Run Tests**.

## Sample input

four ideas

## Expected output

```text
["Clinic booking", "Allotment planner", "Budget tracker"]
```

## Hints

1. Filter out feasible < 2 first.
2. score = sum of weights[k] * idea[k].
3. Sort by score, then name.localeCompare.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
