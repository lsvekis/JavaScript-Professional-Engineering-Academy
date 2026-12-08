# exercise-087-a: The account has no balance

Type A (explore and modify) · Lesson 87: Classes and constructors

## Objective

Create instances with new and use this correctly.

## Instructions

1. Predict, then run.
2. Call the method on the instance so the deposit reaches the account and the output is `Ben: 50`.
3. Press **Run Tests**.

## Sample input

deposit 50

## Expected output

```text
Ben: 50
```

## Hints

1. What is this when you call deposit(50) on its own?
2. It is undefined: the method lost its object.
3. Call acc.deposit(50), or bind it: acc.deposit.bind(acc).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
