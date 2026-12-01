# exercise-075-b: Inject the storage

Type B (complete the implementation) · Lesson 75: Building maintainable browser applications

## Objective

Pass a dependency instead of using a global.

## Instructions

1. Complete `createRecent(storage, key, max)` using only the `storage` argument and JSON.
2. `add(term)` moves the term to the front without duplicates and keeps at most `max` items.
3. Press **Run Tests**.

## Sample input

lamp, mug, lamp, desk, rug

## Expected output

```text
rug, desk, lamp ["rug","desk","lamp"]
```

## Hints

1. list: try { return JSON.parse(storage.getItem(key)) ?? []; } catch { return []; }
2. const next = [term, ...list().filter((t) => t !== term)].slice(0, max);
3. storage.setItem(key, JSON.stringify(next));

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
