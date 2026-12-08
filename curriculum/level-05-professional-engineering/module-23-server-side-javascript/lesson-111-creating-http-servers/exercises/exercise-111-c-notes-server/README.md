# exercise-111-c: A notes server

Type C (build independently) · Lesson 111: Creating HTTP servers

## Objective

Build a small server with list, create and read endpoints, validation and 404s.

## Instructions

1. Write `createNotesServer()` using academy.createServer.
2. Store notes in an array inside the function, trimmed.
3. Press **Run Tests**.

## Sample input

five requests

## Expected output

```text
POST /notes 201 {"id":1,"text":"Buy milk"}
POST /notes 400 {"error":"text is required"}
GET /notes 200 [{"id":1,"text":"Buy milk"}]
GET /notes/1 200 {"id":1,"text":"Buy milk"}
GET /notes/7 404 {"error":"Not found"}
```

## Hints

1. Write a send(res, status, data) helper first.
2. Match /notes/:id with /^\/notes\/(\d+)$/.
3. Read the body with await req.text() and JSON.parse in try/catch.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
