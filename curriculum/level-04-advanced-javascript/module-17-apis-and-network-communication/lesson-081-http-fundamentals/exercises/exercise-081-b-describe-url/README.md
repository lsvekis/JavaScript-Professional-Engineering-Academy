# exercise-081-b: Describe a request

Type B (complete the implementation) · Lesson 81: HTTP fundamentals

## Objective

Read URL parts with the URL API.

## Instructions

1. Complete `describeRequest(method, address)`.
2. Use `url.pathname`, `url.host` and the parameter names from `url.searchParams.keys()`.
3. With no parameters, print `(0 params)`. Press **Run Tests**.

## Sample input

two addresses

## Expected output

```text
GET /products (2 params: category, sort) on api.example.com
DELETE /todos/3 (0 params) on api.example.com
```

## Hints

1. const url = new URL(address);
2. const names = [...url.searchParams.keys()];
3. names.length ? "(" + names.length + " params: " + names.join(", ") + ")" : "(0 params)"

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
