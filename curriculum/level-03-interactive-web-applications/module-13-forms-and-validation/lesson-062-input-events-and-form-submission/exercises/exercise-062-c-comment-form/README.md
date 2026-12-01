# exercise-062-c: A comment form

Type C (build independently) · Lesson 62: Input events and form submission

## Objective

Handle submit, validate emptiness and reset.

## Instructions

1. Handle the form's `submit` event and call preventDefault.
2. Ignore comments that are empty after trimming; otherwise add an li with the trimmed text and reset the form.
3. Submit `  Nice post! ` and then an empty comment, log the number of comments, then press **Run Tests**.

## Sample input

"  Nice post! ", then ""

## Expected output

```text
1
```

## Hints

1. const text = form.elements.text.value.trim();
2. if (!text) return;
3. form.reset() clears the textarea.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
