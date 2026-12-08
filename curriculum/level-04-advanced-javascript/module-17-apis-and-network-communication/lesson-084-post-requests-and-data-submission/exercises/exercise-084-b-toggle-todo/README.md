# exercise-084-b: Toggle a todo

Type B (complete the implementation) · Lesson 84: POST requests and data submission

## Objective

Read, then PATCH a resource.

## Instructions

1. Complete `toggleTodo(id)` with a GET followed by a PATCH that flips `done`.
2. Use JSON with the right Content-Type and return the text from the PATCH response.
3. Press **Run Tests**.

## Sample input

1, 2

## Expected output

```text
Read the fetch chapter: not done
Build the weather widget: done
```

## Hints

1. const todo = await (await fetch(url)).json();
2. fetch(url, { method: "PATCH", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ done: !todo.done }) })
3. const t = await res.json(); return t.title + ": " + (t.done ? "done" : "not done");

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
