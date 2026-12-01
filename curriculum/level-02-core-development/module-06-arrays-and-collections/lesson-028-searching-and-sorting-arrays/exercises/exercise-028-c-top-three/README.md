# exercise-028-c: Top three without changing the data

Type C (build independently) · Lesson 28: Searching and sorting arrays

## Objective

Sort a copy by a property and take the first elements.

## Instructions

1. Write `topThree(list)` that returns the names of the three highest scores, highest first.
2. It must not change `players` (sort a copy).
3. Print `Grace, Margaret, Ada`.
4. Press **Run Tests**.

## Sample input

four players

## Expected output

```text
Grace, Margaret, Ada
```

## Hints

1. Copy with [...list] before sorting.
2. Sort with (a, b) => b.score - a.score, then slice(0, 3).
3. return [...list].sort((a, b) => b.score - a.score).slice(0, 3).map((p) => p.name);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
