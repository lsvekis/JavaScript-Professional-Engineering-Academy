# exercise-065-b: Accessible error helper

Type B (complete the implementation) · Lesson 65: Accessible form feedback

## Objective

Keep text, aria-invalid and aria-describedby in sync.

## Instructions

1. Complete `setError(field, message)` as the comments describe.
2. Calling it with `""` clears the text and removes `aria-invalid`.
3. Press **Run Tests**.

## Sample input

Enter a city

## Expected output

```text
true city-error Enter a city
```

## Hints

1. const id = field.id + "-error";
2. field.setAttribute("aria-describedby", id);
3. message ? setAttribute(...) : removeAttribute("aria-invalid")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
