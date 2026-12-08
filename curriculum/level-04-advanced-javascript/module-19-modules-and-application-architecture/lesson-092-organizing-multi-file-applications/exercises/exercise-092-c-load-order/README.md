# exercise-092-c: A module load order

Type C (build independently) · Lesson 92: Organizing multi-file applications

## Objective

Order modules so every dependency loads first.

## Instructions

1. Write `loadOrder(graph)` with a depth-first search.
2. Add a file to the result after all its imports have been added.
3. Detect cycles with a set of files currently being visited. Press **Run Tests**.

## Sample input

five modules

## Expected output

```text
logic.js, format.js, ui.js, api.js, main.js
```

## Hints

1. Keep done (Set) and visiting (Set) plus a result array.
2. visit(file, path): if visiting has file, throw with [...path, file].
3. After visiting all imports, push file and mark it done.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
