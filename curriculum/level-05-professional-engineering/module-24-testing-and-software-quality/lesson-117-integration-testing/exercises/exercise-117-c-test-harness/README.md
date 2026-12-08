# exercise-117-c: A reusable test harness

Type C (build independently) · Lesson 117: Integration testing

## Objective

Write a helper that creates an app with seeded data and a simple client for tests.

## Instructions

1. Write `async function createHarness(buildApp, seed)`.
2. Run the seed after the app has created its tables.
3. Press **Run Tests**.

## Sample input

two tests

## Expected output

```text
✓ seeded notes are listed
✓ posting stores a row
2 passed, 0 failed
```

## Hints

1. const db = academy.db(); const server = await buildApp(db);
2. for (const sql of seed) await db.exec(sql);
3. const call = async (m, u, b) => { const r = await server.request(m, u, b ? { body: b } : {}); return { status: r.status, body: r.json() }; };

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
