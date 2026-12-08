# exercise-095-b: Flatten the nesting

Type B (complete the implementation) · Lesson 95: Refactoring and separation of concerns

## Objective

Rewrite nested conditionals as guard clauses.

## Instructions

1. Write `ticketPrice` using early returns and throws.
2. Do not use `else`.
3. Press **Run Tests**.

## Sample input

four visitors

## Expected output

```text
5, 8, 9, 12
```

## Hints

1. Start with the error cases: if (age === undefined) throw ...
2. Then if (age < 12) return 5; if (isMember) return 8;
3. Finally return day === "Tue" ? 9 : 12;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
