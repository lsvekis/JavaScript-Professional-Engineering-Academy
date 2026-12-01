# exercise-046-c: Scoped report

Type C (build independently) · Lesson 46: Global, function and block scope

## Objective

Write a function that keeps all working variables local.

## Instructions

1. `summarize(scores)` returns `"N scores, best B, average A"` with the average rounded to one decimal.
2. Declare every working variable inside the function, with `const` or `let` in the smallest block that needs it. Return `"No scores"` for an empty array.
3. Print `summarize([70, 85, 92])` and `summarize([])`.
4. Press **Run Tests**.

## Sample input

two arrays

## Expected output

```text
3 scores, best 92, average 82.3
No scores
```

## Hints

1. Handle the empty case first.
2. Math.max(...scores) gives the best.
3. (sum / scores.length).toFixed(1)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
