# exercise-084-a: The server says the body is not JSON

Type A (explore and modify) · Lesson 84: POST requests and data submission

## Objective

Serialise the body and set the content type.

## Instructions

1. Predict, then run.
2. Send the todo as JSON with the right header so it prints `201 created`.
3. Press **Run Tests**.

## Sample input

{ title: "Buy stamps" }

## Expected output

```text
201 created
```

## Hints

1. What does fetch do with an object body?
2. body: JSON.stringify({ title: "Buy stamps" })
3. headers: { "Content-Type": "application/json" }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
