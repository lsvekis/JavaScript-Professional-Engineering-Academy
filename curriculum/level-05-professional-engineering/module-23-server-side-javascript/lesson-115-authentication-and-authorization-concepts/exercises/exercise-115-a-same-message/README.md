# exercise-115-a: Do not reveal which part was wrong

Type A (explore and modify) · Lesson 115: Authentication and authorization concepts

## Objective

Return one message for an unknown user and a wrong password.

## Instructions

1. Predict, then run.
2. Return `Invalid email or password` for both failures.
3. Press **Run Tests**.

## Sample input

three sign-ins

## Expected output

```text
Invalid email or password
Invalid email or password
Welcome
```

## Hints

1. What differs between the two failure messages?
2. Use one generic message.
3. if (!users[email] || users[email] !== hash(password)) return "Invalid email or password";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
