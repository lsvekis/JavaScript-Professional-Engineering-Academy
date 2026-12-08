# exercise-114-a: Use parameters

Type A (explore and modify) · Lesson 114: Database integration fundamentals

## Objective

Replace a string-built query with a parameterised one.

## Instructions

1. Predict, then run.
2. Use a `?` placeholder and pass `[author]` so the input is treated as data.
3. Press **Run Tests**.

## Sample input

author with injected SQL

## Expected output

```text
0 books found
```

## Hints

1. How does the input change the SQL text?
2. Placeholders send values separately.
3. db.all("SELECT title FROM books WHERE author = ?", [author])

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
