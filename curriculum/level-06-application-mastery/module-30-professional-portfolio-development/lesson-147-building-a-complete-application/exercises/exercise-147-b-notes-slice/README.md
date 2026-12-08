# exercise-147-b: A notes slice

Type B (complete the implementation) · Lesson 147: Building a complete application

## Objective

Build repository, service and view for one feature.

## Instructions

1. Write `createNotesApp()` with a repository object and a service inside it.
2. Press **Run Tests**.

## Sample input

three adds and two toggles

## Expected output

```text
Added #1 Note cannot be empty Added #2 Toggled #1 No note #9
["[ ] Book room", "[x] Buy chalk"]
```

## Hints

1. A Map for notes and a nextId counter.
2. Sort a copy: (a, b) => a.done - b.done || a.id - b.id.
3. Return strings from add and toggle.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
