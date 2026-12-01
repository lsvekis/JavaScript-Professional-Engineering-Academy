# exercise-054-c: Re-render the to-do list

Type C (build independently) · Lesson 54: Creating and removing elements

## Objective

Render from data so repeated renders never duplicate items.

## Instructions

1. `renderTodos(list, todos)` shows one `li` per todo (`{ text, done }`). Done items have the text `"✓ TEXT"` and the class `done`.
2. Calling it again must replace the old items, not add more. Return the number of items shown.
3. Render `[{ text: "Pay rent", done: true }, { text: "Call Sam", done: false }]` twice, then print `document.querySelectorAll("#todos li").length`.
4. Press **Run Tests**.

## Sample input

two todos, rendered twice

## Expected output

```text
2
```

## Hints

1. Build an array of li elements with map.
2. list.replaceChildren(...items) clears and inserts in one step.
3. if (t.done) li.classList.add("done");

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
