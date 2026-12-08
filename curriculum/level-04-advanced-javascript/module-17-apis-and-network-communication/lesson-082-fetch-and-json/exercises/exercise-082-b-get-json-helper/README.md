# exercise-082-b: Write getJSON

Type B (complete the implementation) · Lesson 82: Fetch and JSON

## Objective

Centralise fetch, status checks and parsing.

## Instructions

1. Complete `getJSON(path)`.
2. Return the data for ok responses; throw `HTTP <status>: <error>` otherwise, using the `error` field of the JSON body.
3. Press **Run Tests**.

## Sample input

/users/2, /users/7

## Expected output

```text
Ben Ito
HTTP 404: User 7 not found
```

## Hints

1. const res = await fetch("https://api.example.com" + path);
2. const data = await res.json();
3. if (!res.ok) throw new Error("HTTP " + res.status + ": " + data.error);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
