# exercise-133-c: A points-transfer service

Type C (build independently) · Lesson 133: Repository and service layers

## Objective

Write a service that enforces rules over a repository and leaves data unchanged when a rule fails.

## Instructions

1. Write `createTransferService(accounts)`.
2. Check every rule before saving anything.
3. Press **Run Tests**.

## Sample input

two accounts

## Expected output

```text
{from: 70, to: 90}
Not enough points
Unknown account zoe
Cannot transfer to the same account
Points must be a positive whole number
70 90
```

## Hints

1. Number.isInteger(points) && points > 0.
2. Load both accounts and check them before changing either.
3. Subtract and add on the copies, then save both.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
