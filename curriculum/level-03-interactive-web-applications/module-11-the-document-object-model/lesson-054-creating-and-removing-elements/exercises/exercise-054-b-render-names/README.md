# exercise-054-b: Render the team

Type B (complete the implementation) · Lesson 54: Creating and removing elements

## Objective

Create one element per array item.

## Instructions

1. Add an `li` for each name, in order, using createElement and textContent (not innerHTML).
2. Press **Run Tests**.

## Sample input

three names

## Expected output

```text
#team has Ada, Grace, Linus
```

## Hints

1. Loop over names.
2. Create, set textContent, append.
3. for (const n of names) { const li = document.createElement("li"); li.textContent = n; team.append(li); }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
