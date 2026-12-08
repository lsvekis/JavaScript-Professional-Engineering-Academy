# exercise-134-b: Inject the storage

Type B (complete the implementation) · Lesson 134: Dependency injection

## Objective

Refactor a service that creates its own storage so the storage is injected.

## Instructions

1. Change `createCounterService` to use the injected store.
2. Press **Run Tests**.

## Sample input

a shared Map

## Expected output

```text
42
1
42 1
```

## Hints

1. Destructure { store } from the parameter.
2. Remove the new Map() line.
3. function createCounterService({ store }) { ... }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
