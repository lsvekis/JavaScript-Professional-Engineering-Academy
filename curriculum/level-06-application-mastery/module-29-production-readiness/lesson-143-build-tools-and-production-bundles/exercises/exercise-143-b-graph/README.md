# exercise-143-b: Resolve a module graph

Type B (complete the implementation) · Lesson 143: Build tools and production bundles

## Objective

Find every module an entry reaches and the order a bundler would include them.

## Instructions

1. Write `bundleOrder(modules, entry)`.
2. Press **Run Tests**.

## Sample input

six modules

## Expected output

```text
["utils.js", "router.js", "api.js", "store.js", "main.js"]
Missing module b.js
```

## Hints

1. Use a recursive visit with a Set of visited names.
2. Visit all imports, then push the module itself.
3. unused.js is never reached from main.js.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
