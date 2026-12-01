# exercise-069-b: Persist a to-do list

Type B (complete the implementation) · Lesson 69: JSON serialization

## Objective

Save and load an array with JSON.

## Instructions

1. Complete `saveTodos` (store under `todos`) and `loadTodos` (return `[]` when nothing is stored).
2. Press **Run Tests**.

## Sample input

two todos

## Expected output

```text
0
2 true
```

## Hints

1. localStorage.setItem("todos", JSON.stringify(todos));
2. const text = localStorage.getItem("todos");
3. return text === null ? [] : JSON.parse(text);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
