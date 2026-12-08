# exercise-083-b: Load the profile with a token

Type B (complete the implementation) · Lesson 83: Query parameters and request headers

## Objective

Send an Authorization header.

## Instructions

1. Complete `loadProfile(token)` with an `Authorization: Bearer <token>` header.
2. Return `Ada Park (Pro)` for a valid token and `Not signed in (401)` otherwise.
3. Press **Run Tests**.

## Sample input

demo-token, wrong

## Expected output

```text
Ada Park (Pro)
Not signed in (401)
```

## Hints

1. fetch(url, { headers: { Authorization: "Bearer " + token } })
2. if (!res.ok) return "Not signed in (" + res.status + ")";
3. const p = await res.json(); return p.name + " (" + p.plan + ")";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
