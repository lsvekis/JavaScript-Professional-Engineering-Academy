# exercise-136-c: An AI usage log

Type C (build independently) · Lesson 136: Using AI as a coding partner

## Objective

Record what each AI suggestion was used for and whether it was verified, then report on it.

## Instructions

1. Write `createAiLog()`.
2. Press **Run Tests**.

## Sample input

three entries

## Expected output

```text
{total: 3, accepted: 2, acceptedUntested: 1, acceptanceRate: "67%"}
task is required
```

## Hints

1. Keep an array of entries in the closure.
2. filter((e) => e.accepted) and then filter((e) => e.testsPassed !== true).
3. Math.round(accepted / total * 100) + "%", guarding total === 0.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
