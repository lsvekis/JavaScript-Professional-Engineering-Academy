# exercise-103-b: Check commit messages

Type B (complete the implementation) · Lesson 103: Git fundamentals

## Objective

Enforce a commit message convention.

## Instructions

1. Write `checkMessage(msg)`.
2. Report problems in the order listed.
3. Press **Run Tests**.

## Sample input

four messages

## Expected output

```text
"Fix cart rounding": ok
"Fixed the bug.": use the imperative mood, ends with a period
"Add product search to the catalogue page with filters and paging": subject too long
"Add tests": missing blank line
```

## Hints

1. const [subject, second] = msg.split("\n");
2. /^(Added|Fixed|Updated)\b/.test(subject)
3. second !== undefined && second !== ""

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
