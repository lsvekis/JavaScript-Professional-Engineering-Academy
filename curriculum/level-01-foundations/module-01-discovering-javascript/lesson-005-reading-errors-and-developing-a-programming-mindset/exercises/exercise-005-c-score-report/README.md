# exercise-005-c: An error-free score report

Type C (build independently) · Lesson 5: Reading errors and developing a programming mindset

## Objective

Build a small program and verify it runs cleanly.

## Instructions

1. Print `Average: 84` (the average of the three scores, calculated).
2. Print `Highest: 89` using `Math.max(...)`.
3. Store the scores in three constants named `score1`, `score2` and `score3`.
4. Run your code until there are no errors, then press **Run Tests**.

## Sample input

78, 85, 89

## Expected output

```text
Average: 84
Highest: 89
```

## Hints

1. Add the three scores together, then divide by 3. Remember precedence from Lesson 3.
2. Math.max(a, b, c) returns the largest of the values you give it.
3. const average = (score1 + score2 + score3) / 3;
console.log("Highest:", Math.max(...));

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
