# exercise-033-b: Search box

Type B (complete the implementation) · Lesson 33: filter and selection

## Objective

Filter by text, ignoring case.

## Instructions

1. Create `results` with filter, using toLowerCase and includes.
2. Print `Emma, Middlemarch, Moby Dick`.
3. Press **Run Tests**.

## Sample input

query "m"

## Expected output

```text
Emma, Middlemarch, Moby Dick
```

## Hints

1. Lower-case both the title and the query.
2. includes returns true or false: ideal for a predicate.
3. books.filter((b) => b.toLowerCase().includes(query.toLowerCase()))

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
