# exercise-066-b: To-do state functions

Type B (complete the implementation) · Lesson 66: Understanding application state

## Objective

Write update functions for a list.

## Instructions

1. Complete `addTodo(text)` and `toggleTodo(id)`.
2. Ids start at 1 and increase.
3. Press **Run Tests**.

## Sample input

Read, Run, toggle 2

## Expected output

```text
[{"id":1,"text":"Read","done":false},{"id":2,"text":"Run","done":true}]
```

## Hints

1. state.todos.push({ id: state.nextId++, text, done: false });
2. Find the todo with find.
3. if (todo) todo.done = !todo.done;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
