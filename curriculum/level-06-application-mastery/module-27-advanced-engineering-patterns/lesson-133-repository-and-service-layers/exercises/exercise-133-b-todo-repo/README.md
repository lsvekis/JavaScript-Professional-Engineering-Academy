# exercise-133-b: A to-do repository

Type B (complete the implementation) · Lesson 133: Repository and service layers

## Objective

Write an in-memory repository with a small, purposeful interface.

## Instructions

1. Write `createTodoRepo()`.
2. Press **Run Tests**.

## Sample input

three todos

## Expected output

```text
{id: 2, title: "Fix bug", done: true}
null
["Write tests", "Deploy"]
```

## Hints

1. Keep a Map and a nextId counter inside the function.
2. complete sets done = true on the stored todo and returns a copy.
3. listOpen filters [...map.values()].

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
