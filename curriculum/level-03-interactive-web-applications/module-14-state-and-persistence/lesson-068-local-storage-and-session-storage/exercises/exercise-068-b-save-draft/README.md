# exercise-068-b: Save a draft

Type B (complete the implementation) · Lesson 68: Local storage and session storage

## Objective

Save on input and restore on load.

## Instructions

1. Restore the saved `draft` into the textarea, using `""` when nothing is saved.
2. Save the textarea's value under `draft` on every `input` event.
3. Press **Run Tests**.

## Sample input

saved "Dear team,"

## Expected output

```text
Dear team, thanks!
```

## Hints

1. draft.value = localStorage.getItem("draft") ?? "";
2. draft.addEventListener("input", ...)
3. localStorage.setItem("draft", draft.value);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
