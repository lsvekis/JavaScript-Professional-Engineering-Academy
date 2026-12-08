# exercise-112-a: Created, not OK

Type A (explore and modify) · Lesson 112: REST API design

## Objective

Answer a successful POST with 201 and a Location header.

## Instructions

1. Predict, then run.
2. Set status 201 and a `Location` header pointing at `/users/<id>`.
3. Press **Run Tests**.

## Sample input

POST /users { name: "Ada" }

## Expected output

```text
201 /users/1 {"id":1,"name":"Ada"}
```

## Hints

1. Which status means a resource was created?
2. Location tells the client the new URL.
3. res.statusCode = 201; res.setHeader("Location", "/users/" + user.id);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
