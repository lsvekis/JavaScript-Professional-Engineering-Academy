# exercise-114-b: A contacts repository

Type B (complete the implementation) · Lesson 114: Database integration fundamentals

## Objective

Write repository functions around a contacts table.

## Instructions

1. Write `createContactRepo(db)`.
2. Use parameters in every query.
3. Press **Run Tests**.

## Sample input

two contacts

## Expected output

```text
{id: 1, name: "Sam", email: "sam@example.com"}
Ada, Sam
null
```

## Hints

1. Normalise with email.trim().toLowerCase() in add and findByEmail.
2. db.get returns undefined when nothing matches; use ?? null.
3. add resolves to (await db.run(...)).lastID.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
