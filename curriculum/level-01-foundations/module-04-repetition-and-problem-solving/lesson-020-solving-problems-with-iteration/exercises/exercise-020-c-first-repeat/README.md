# exercise-020-c: First repeated ticket

Type C (build independently) · Lesson 20: Solving problems with iteration

## Objective

Plan and write a search with nested loops and an early exit.

## Instructions

1. Find the first ticket that appears again later in the list (the earliest second occurrence).
2. Store it in `repeated` (or "none") and print `First repeat: T9`.
3. Stop searching as soon as the answer is known.
4. Press **Run Tests**.

## Sample input

five tickets

## Expected output

```text
First repeat: T9
```

## Hints

1. For each position j, check whether the same ticket appeared at an earlier position i.
2. Outer loop j from 1, inner loop i from 0 to j - 1. The first j with a match is the answer.
3. When tickets[i] === tickets[j], set repeated and leave both loops (a flag or a label).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
