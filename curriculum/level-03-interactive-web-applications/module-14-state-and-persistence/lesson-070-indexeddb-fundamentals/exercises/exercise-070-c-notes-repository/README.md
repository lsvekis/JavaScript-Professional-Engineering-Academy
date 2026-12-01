# exercise-070-c: A notes repository

Type C (build independently) · Lesson 70: IndexedDB fundamentals

## Objective

Hide IndexedDB behind a small async API.

## Instructions

1. Write `createNotesRepo()` that opens the database and resolves with `{ add, byTag, remove }`.
2. Add `Plan sprint` (work), `Buy bread` (home) and `Email Li` (work); log the work texts joined with `, `; remove the first work note by its id; log the number of work notes.
3. Press **Run Tests**.

## Sample input

three notes

## Expected output

```text
Plan sprint, Email Li
1
```

## Hints

1. Reuse a done(request) helper.
2. store.createIndex("byTag", "tag") inside onupgradeneeded.
3. byTag: done(tx.objectStore("notes").index("byTag").getAll(tag))

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
