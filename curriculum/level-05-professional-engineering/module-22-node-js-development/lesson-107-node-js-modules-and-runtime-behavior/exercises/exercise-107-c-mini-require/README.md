# exercise-107-c: Build a module loader

Type C (build independently) · Lesson 107: Node.js modules and runtime behavior

## Objective

Implement require() with caching and circular-dependency safety.

## Instructions

1. Write `createRequire(sources)`.
2. Use `new Function("module", "exports", "require", code)` to run a module.
3. Press **Run Tests**.

## Sample input

two modules that require each other

## Expected output

```text
a b a
```

## Hints

1. Keep a cache object inside createRequire.
2. Create module = { exports: {} }, store it, then run the code.
3. return module.exports at the end; check the cache first.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
