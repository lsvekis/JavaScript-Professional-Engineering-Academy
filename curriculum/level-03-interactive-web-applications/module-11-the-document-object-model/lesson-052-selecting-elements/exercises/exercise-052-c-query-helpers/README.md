# exercise-052-c: Query helpers

Type C (build independently) · Lesson 52: Selecting elements

## Objective

Write reusable selection helpers with scoped searches.

## Instructions

1. `textsOf(selector, root = document)` returns an array of the trimmed text of every match inside root.
2. `countIn(sectionId, selector)` returns how many matches are inside the section with that id, or 0 if the section does not exist.
3. Print `textsOf(".task")` and `countIn("todo", ".task")`.
4. Press **Run Tests**.

## Sample input

two sections

## Expected output

```text
["Write report", "Pay invoice", "Book venue"]
2
```

## Hints

1. root.querySelectorAll(selector) searches inside root.
2. Spread into an array and map to textContent.trim().
3. const section = document.getElementById(sectionId); if (!section) return 0;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
