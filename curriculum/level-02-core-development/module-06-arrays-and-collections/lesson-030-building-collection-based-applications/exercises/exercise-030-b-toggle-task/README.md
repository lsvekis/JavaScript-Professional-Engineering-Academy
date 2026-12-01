# exercise-030-b: Toggle a task

Type B (complete the implementation) · Lesson 30: Building collection-based applications

## Objective

Update an item found by id.

## Instructions

1. Use find to get the task.
2. Flip `done` with `!` and return the new value; return null when the id is unknown.
3. Expected: `true false null`.
4. Press **Run Tests**.

## Sample input

ids 1, 2, 5

## Expected output

```text
true false null
```

## Hints

1. const task = tasks.find(...)
2. Check for undefined before changing it.
3. task.done = !task.done; return task.done;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
