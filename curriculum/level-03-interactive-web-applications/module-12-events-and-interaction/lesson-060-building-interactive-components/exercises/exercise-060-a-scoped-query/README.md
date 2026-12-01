# exercise-060-a: Keep components separate

Type A (explore and modify) · Lesson 60: Building interactive components

## Objective

Query inside the component's root.

## Instructions

1. Predict, then run.
2. Make each component update only its own span.
3. Press **Run Tests**.

## Sample input

like post 2

## Expected output

```text
0 1
```

## Hints

1. document.querySelector searches the whole page.
2. Search from root instead.
3. root.querySelector("span").textContent = likes;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
