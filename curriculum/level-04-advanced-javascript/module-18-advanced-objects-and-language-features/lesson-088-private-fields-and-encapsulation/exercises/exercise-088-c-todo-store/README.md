# exercise-088-c: An encapsulated to-do store

Type C (build independently) · Lesson 88: Private fields and encapsulation

## Objective

Design a small public API over private state.

## Instructions

1. Write `TodoStore` with the API above.
2. `all` must return copies, so changing them does not change the store.
3. Print `remaining: 1` and `Read (done), Write`. Press **Run Tests**.

## Sample input

two todos, toggle 1

## Expected output

```text
remaining: 1
Read (done), Write
```

## Hints

1. #todos = []; #nextId = 1;
2. get all() { return this.#todos.map((t) => ({ ...t })); }
3. Use this.#todos.find((t) => t.id === id) in toggle.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
