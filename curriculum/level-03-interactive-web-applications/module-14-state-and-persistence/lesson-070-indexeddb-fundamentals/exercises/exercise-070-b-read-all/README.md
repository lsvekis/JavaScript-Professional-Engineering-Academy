# exercise-070-b: Read every record

Type B (complete the implementation) · Lesson 70: IndexedDB fundamentals

## Objective

Read a store with getAll inside oncomplete.

## Instructions

1. When the writing transaction completes, open a new (read-only) transaction and request `getAll()` on the cities store.
2. In the request's `onsuccess`, log the names joined with `, `.
3. Press **Run Tests**.

## Sample input

three cities

## Expected output

```text
Accra, Lima, Oslo
```

## Hints

1. const request = db.transaction("cities").objectStore("cities").getAll();
2. request.onsuccess = () => { ... request.result ... };
3. request.result.map((c) => c.name).join(", ")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
