# exercise-111-b: A sendJson helper

Type B (complete the implementation) · Lesson 111: Creating HTTP servers

## Objective

Write a helper that every handler can use to send JSON consistently.

## Instructions

1. Write `sendJson(res, status, data)`.
2. Use TextEncoder to count bytes (ü is two bytes).
3. Press **Run Tests**.

## Sample input

{ city: "Zürich", temp: 4 }

## Expected output

```text
200 application/json; charset=utf-8 27 {"city":"Zürich","temp":4}
```

## Hints

1. const body = JSON.stringify(data);
2. new TextEncoder().encode(body).length gives the byte length.
3. res.statusCode = status; res.setHeader(...); res.end(body);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
