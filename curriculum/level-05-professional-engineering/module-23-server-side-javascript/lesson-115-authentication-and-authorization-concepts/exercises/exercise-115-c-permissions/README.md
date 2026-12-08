# exercise-115-c: Role-based permissions

Type C (build independently) · Lesson 115: Authentication and authorization concepts

## Objective

Implement a permission check with roles, ownership and clear status codes.

## Instructions

1. Write `can(user, action, doc)`.
2. Deny by default: only listed combinations are allowed.
3. Press **Run Tests**.

## Sample input

eight checks

## Expected output

```text
401 200 200 403 200 403 200 403
```

## Hints

1. Handle the missing user first.
2. Use a switch on user.role.
3. Return 403 at the end for anything not allowed.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
