# exercise-111-a: The right status code

Type A (explore and modify) · Lesson 111: Creating HTTP servers

## Objective

Answer a missing product with 404 instead of 200.

## Instructions

1. Predict, then run.
2. Set `res.statusCode = 404` when the product does not exist.
3. Press **Run Tests**.

## Sample input

/products/1 and /products/9

## Expected output

```text
200 {"id":1,"name":"Desk lamp"}
404 {"error":"Product not found"}
```

## Hints

1. What does a client use to decide whether a request worked?
2. The body says error but the status says success.
3. if (!name) res.statusCode = 404;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
