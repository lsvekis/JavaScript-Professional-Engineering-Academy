# exercise-135-b: Fall back to the last good value

Type B (complete the implementation) · Lesson 135: Error boundaries and failure recovery

## Objective

Return cached data with a stale flag when a fetch fails.

## Instructions

1. Write `createPriceClient(fetchPrice)`.
2. Press **Run Tests**.

## Sample input

one success, then failures

## Expected output

```text
{price: 30, stale: false}
{price: 30, stale: true}
error: timeout
```

## Hints

1. Keep a Map of sku -> last price.
2. try { const price = await fetchPrice(sku); ... } catch (e) { ... }
3. if (cache.has(sku)) return { price: cache.get(sku), stale: true }; throw e;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
