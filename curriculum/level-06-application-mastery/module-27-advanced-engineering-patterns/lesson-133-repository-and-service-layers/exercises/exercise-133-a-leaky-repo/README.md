# exercise-133-a: The leaking repository

Type A (explore and modify) · Lesson 133: Repository and service layers

## Objective

See why a repository should return copies.

## Instructions

1. Predict, then run.
2. Make findById return a copy (or null), so the stored plan stays basic until saved.
3. Press **Run Tests**.

## Sample input

one member

## Expected output

```text
basic
```

## Hints

1. Spread the object into a new one.
2. const r = rows.get(id); return r ? { ...r } : null;
3. Unknown ids should still give null.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
