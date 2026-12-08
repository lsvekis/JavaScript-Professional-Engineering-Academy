# exercise-078-c: Load a dashboard in parallel

Type C (build independently) · Lesson 78: Promises

## Objective

Combine several promises and handle partial failure.

## Instructions

1. Write `loadDashboard()` using `Promise.allSettled`.
2. It resolves with `{ sales, visitors, alerts }`, using `null` for any part that failed.
3. Print the summary line (`n/a` for null) and press **Run Tests**.

## Sample input

alerts fail

## Expected output

```text
sales 1200 | visitors 350 | alerts n/a
```

## Hints

1. const [s, v, a] = await Promise.allSettled([loadSales(), loadVisitors(), loadAlerts()]);
2. const val = (r) => (r.status === "fulfilled" ? r.value : null);
3. Use ?? "n/a" when printing.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
