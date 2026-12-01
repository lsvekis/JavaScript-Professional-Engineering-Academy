# exercise-074-b: Filter and sort books

Type B (complete the implementation) · Lesson 74: Filtering, searching and pagination

## Objective

Combine search, filter and sort without mutating.

## Instructions

1. Complete `query(list, options)`.
2. Search titles ignoring case, filter by genre unless `all`, then sort a copy by title (A–Z) or year (oldest first).
3. Press **Run Tests**.

## Sample input

two queries

## Expected output

```text
Dune, Neuromancer
Dracula, Dune
```

## Hints

1. list.filter((b) => b.title.toLowerCase().includes(q.toLowerCase()))
2. genre === "all" || b.genre === genre
3. [...result].sort((a, b) => sort === "year" ? a.year - b.year : a.title.localeCompare(b.title))

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
