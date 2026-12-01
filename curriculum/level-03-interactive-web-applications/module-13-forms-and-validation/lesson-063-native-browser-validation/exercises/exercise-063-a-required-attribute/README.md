# exercise-063-a: Make the field required

Type A (explore and modify) · Lesson 63: Native browser validation

## Objective

Let the browser enforce a rule.

## Instructions

1. Predict, then run.
2. Add the `required` constraint to the field from JavaScript (set the property or the attribute) before checking it.
3. Press **Run Tests**.

## Sample input

an empty field

## Expected output

```text
false
```

## Hints

1. Fields have a required property.
2. name.required = true;
3. Do it before checkValidity().

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
