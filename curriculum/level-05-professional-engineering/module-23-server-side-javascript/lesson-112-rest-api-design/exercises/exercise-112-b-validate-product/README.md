# exercise-112-b: Validate a product body

Type B (complete the implementation) · Lesson 112: REST API design

## Objective

Return every validation problem with its field name.

## Instructions

1. Write `validateProduct(body)`.
2. Collect all problems; do not stop at the first.
3. Press **Run Tests**.

## Sample input

an invalid and a valid body

## Expected output

```text
[{"field":"name","message":"must be 2-60 characters"},{"field":"price","message":"must be a positive number"},{"field":"category","message":"must be one of lamps, desks, chairs"},{"field":"tags","message":"must be an array of strings"}]
[]
```

## Hints

1. const errors = []; const add = (field, message) => errors.push({ field, message });
2. typeof body.name === "string" && body.name.trim().length between 2 and 60
3. tags: body.tags !== undefined && !(Array.isArray(body.tags) && body.tags.every((t) => typeof t === "string"))

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
