# exercise-043-a: Stop the crash

Type A (explore and modify) · Lesson 43: Optional chaining

## Objective

Use optional chaining where data may be missing.

## Instructions

1. Predict, then run.
2. Make it print `Ada reports to Grace` and `Alan reports to nobody`.
3. Press **Run Tests**.

## Sample input

two users

## Expected output

```text
Ada reports to Grace
Alan reports to nobody
```

## Hints

1. Which user has no manager?
2. Use ?. before name.
3. u.manager?.name ?? "nobody"

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
