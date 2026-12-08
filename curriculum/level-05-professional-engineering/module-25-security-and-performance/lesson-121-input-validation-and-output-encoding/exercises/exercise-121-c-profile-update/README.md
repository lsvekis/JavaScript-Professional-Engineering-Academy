# exercise-121-c: A safe profile update

Type C (build independently) · Lesson 121: Input validation and output encoding

## Objective

Validate and filter a profile update so only allowed fields change.

## Instructions

1. Write `updateProfile(user, body)`.
2. Collect all errors.
3. Press **Run Tests**.

## Sample input

a valid and a malicious update

## Expected output

```text
{"ok":true,"user":{"id":7,"role":"member","displayName":"Ada L.","bio":"Engineer","website":"https://ada.example"}}
{"ok":false,"errors":["role cannot be changed","website must start with https://"]}
Ada member
```

## Hints

1. Loop over Object.entries(body) and check each key against the allowed list.
2. Build changes in a new object, then return { ...user, ...changes }.
3. Check website with startsWith("https://").

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
