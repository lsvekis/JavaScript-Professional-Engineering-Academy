# exercise-099-b: Delete old cache versions

Type B (complete the implementation) · Lesson 99: Service workers and offline applications

## Objective

Write the activate step's cleanup logic.

## Instructions

1. Write `oldCaches(keys, current, prefix)`.
2. It must be pure (just filtering names), so a service worker's activate handler can use it with `caches.keys()`.
3. Press **Run Tests**.

## Sample input

five cache names

## Expected output

```text
["notes-v1", "notes-v2"]
[]
```

## Hints

1. Use filter.
2. k.startsWith(prefix) && k !== current
3. notes-images-v1 does not start with notes-v.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
