# exercise-114-c: A database-backed API

Type C (build independently) · Lesson 114: Database integration fundamentals

## Objective

Connect routes to a repository with validation and conflict handling.

## Instructions

1. Write `async function createApi(db)` that creates the table and returns academy.createServer(...).
2. Use LIKE with a parameter for search (the stand-in's LIKE ignores case, like SQLite).
3. Catch the UNIQUE error and answer 409.
4. Press **Run Tests**.

## Sample input

six requests

## Expected output

```text
POST /contacts 201 {"id":1,"name":"Ada Lovelace","email":"ada@example.com"}
POST /contacts 201 {"id":2,"name":"Alan Turing","email":"alan@example.com"}
POST /contacts 409 {"error":"Email already exists"}
POST /contacts 400 {"error":"name and a valid email are required"}
GET /contacts?q=ADA 200 [{"id":1,"name":"Ada Lovelace","email":"ada@example.com"}]
GET /contacts/5 404 {"error":"Not found"}
```

## Hints

1. await db.exec("CREATE TABLE contacts (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL)")
2. if (/UNIQUE/.test(e.message)) return send(res, 409, ...)
3. db.all("SELECT id, name, email FROM contacts WHERE name LIKE ? ORDER BY name", ["%" + q + "%"])

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
