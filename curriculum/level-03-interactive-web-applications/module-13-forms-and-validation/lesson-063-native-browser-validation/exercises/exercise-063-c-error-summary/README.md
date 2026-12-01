# exercise-063-c: An error summary

Type C (build independently) · Lesson 63: Native browser validation

## Objective

Collect every invalid field on submit.

## Instructions

1. Write `invalidNames(form)` that returns the `name` of every control in `form.elements` whose `validity.valid` is false.
2. Set user to `Al`, email to `al@example.com` and age to `9`, then log the names joined with `, `.
3. Note: minlength is only checked after a person edits a field, so `Al` counts as valid here. Press **Run Tests**.

## Sample input

Al, al@example.com, 9

## Expected output

```text
age
```

## Hints

1. [...form.elements] gives every control, including the button.
2. Filter by !el.validity.valid and keep only those with a name.
3. map((el) => el.name)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
