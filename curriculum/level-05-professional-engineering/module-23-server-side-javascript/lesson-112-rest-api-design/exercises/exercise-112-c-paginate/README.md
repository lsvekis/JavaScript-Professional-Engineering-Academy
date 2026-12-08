# exercise-112-c: A pagination helper

Type C (build independently) · Lesson 112: REST API design

## Objective

Write a reusable paginate function with links for the next and previous pages.

## Instructions

1. Write `paginate(rows, query, basePath)`.
2. pages is at least 1, even for an empty list.
3. Press **Run Tests**.

## Sample input

12 rows, page 2, limit 5

## Expected output

```text
{"data":[6,7,8,9,10],"meta":{"page":2,"limit":5,"total":12,"pages":3},"links":{"next":"/orders?page=3&limit=5","prev":"/orders?page=1&limit=5"}}
{"page":1,"limit":100,"total":12,"pages":1}
```

## Hints

1. Number(query.get("limit")) || 10, then Math.min(Math.max(...)).
2. pages = Math.max(1, Math.ceil(total / limit)).
3. const link = (p) => `${basePath}?page=${p}&limit=${limit}`;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
