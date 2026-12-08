# exercise-122-a: Replace innerHTML

Type A (explore and modify) · Lesson 122: Cross-site scripting and unsafe DOM operations

## Objective

Render a user's message without creating elements from it.

## Instructions

1. Predict, then run.
2. Create the li with createElement and set textContent instead.
3. Press **Run Tests**.

## Sample input

a message containing an <img> tag

## Expected output

```text
images on the wall: 0
```

## Hints

1. Which property treats the value as text?
2. Avoid innerHTML entirely here.
3. const li = document.createElement("li"); li.textContent = message; wall.append(li);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
