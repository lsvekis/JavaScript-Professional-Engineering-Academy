# exercise-083-c: A search client with pages

Type C (build independently) · Lesson 83: Query parameters and request headers

## Objective

Combine parameters, headers and pagination.

## Instructions

1. Write `search(term, page)` building the URL with searchParams (`q`, `limit=2`, `page`).
2. Return the product names, the page and the total number of pages from `X-Total-Count`.
3. Loop over all pages for the term `o`, print one line per page, and press **Run Tests**.

## Sample input

term o

## Expected output

```text
page 1/2: Notebook, Water bottle
page 2/2: Plant pot
```

## Hints

1. Which products contain o? Check the list in the practice API.
2. pages = Math.ceil(Number(res.headers.get("X-Total-Count")) / 2)
3. Loop while page <= pages.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
