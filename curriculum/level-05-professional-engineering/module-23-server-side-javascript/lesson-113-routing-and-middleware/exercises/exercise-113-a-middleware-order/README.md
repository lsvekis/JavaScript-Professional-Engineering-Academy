# exercise-113-a: Middleware order

Type A (explore and modify) · Lesson 113: Routing and middleware

## Objective

Put the body parser before the handler that needs it.

## Instructions

1. Predict, then run.
2. Reorder the chain so parsing happens first.
3. Press **Run Tests**.

## Sample input

raw JSON body

## Expected output

```text
order for lamp
```

## Hints

1. Middleware runs in array order.
2. Which step needs the other's result?
3. const chain = [parseJson, createOrder];

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
