# exercise-079-b: Load with a fallback

Type B (complete the implementation) · Lesson 79: Async and await

## Objective

Use try/catch with await.

## Instructions

1. Complete `loadUserName(id)` with await and try/catch.
2. Return the name, or `Unknown user` when the status is not ok or anything throws.
3. Press **Run Tests**.

## Sample input

3, then 42

## Expected output

```text
Cy Moreau
Unknown user
```

## Hints

1. const res = await fetch("https://api.example.com/users/" + id);
2. if (!res.ok) throw new Error("HTTP " + res.status);
3. catch { return "Unknown user"; }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
