# exercise-031-c: Tally the votes

Type C (build independently) · Lesson 31: forEach and iteration

## Objective

Count values into an object with forEach.

## Instructions

1. Create `const tally = {}`.
2. Use forEach to add 1 to `tally[vote]` for each vote, starting from 0 when the key is missing.
3. Print `tea: 3, coffee: 2, juice: 1` (in that order of first appearance).
4. Press **Run Tests**.

## Sample input

six votes

## Expected output

```text
tea: 3, coffee: 2, juice: 1
```

## Hints

1. tally[vote] is undefined the first time.
2. tally[vote] = (tally[vote] || 0) + 1;
3. Object.entries(tally).map(([k, v]) => `${k}: ${v}`).join(", ")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
