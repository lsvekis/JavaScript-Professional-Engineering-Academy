# exercise-140-a: The key in the browser

Type A (explore and modify) · Lesson 140: Integrating AI into JavaScript applications

## Objective

See why an API key in client code is public.

## Instructions

1. Predict, then run.
2. Rewrite pageScript so it calls your own endpoint `/api/chat` with fetch and contains no key.
3. Press **Run Tests**.

## Sample input

a page script

## Expected output

```text
no key in the page
```

## Hints

1. The browser should call your server.
2. Remove the AI_KEY line and the Authorization header.
3. fetch("/api/chat", { method: "POST", body: ... })

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
