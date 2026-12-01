# exercise-065-c: Accessible form submission

Type C (build independently) · Lesson 65: Accessible form feedback

## Objective

Combine validation, messages, focus and a live status.

## Instructions

1. On submit, call preventDefault and check each named field with its `validity`.
2. Write `Required`, `Invalid` or `""` into the field's `<id>-error` element, set or remove `aria-invalid`, focus the first invalid field, and set `#status` to `N error(s)` or `Thanks!`.
3. Fill only the name with `Ana`, submit, log the status text and the focused element's id, then press **Run Tests**.

## Sample input

name Ana, email empty

## Expected output

```text
1 error(s) m
```

## Hints

1. [...form.elements].filter((el) => el.name)
2. el.validity.valueMissing ? "Required" : el.validity.valid ? "" : "Invalid"
3. document.activeElement.id

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
