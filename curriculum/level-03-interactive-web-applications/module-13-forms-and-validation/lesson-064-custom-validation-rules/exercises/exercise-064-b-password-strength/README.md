# exercise-064-b: Password rules

Type B (complete the implementation) · Lesson 64: Custom validation rules

## Objective

Write a pure validator with several rules.

## Instructions

1. Complete `checkPassword(pw)`. Check, in order: at least 10 characters, contains a digit, contains a capital letter.
2. Return the first failing message, or `""` if all pass.
3. Press **Run Tests**.

## Sample input

four passwords

## Expected output

```text
At least 10 characters
Add a number
Add a capital letter
OK
```

## Hints

1. pw.length < 10
2. /\d/.test(pw)
3. /[A-Z]/.test(pw)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
