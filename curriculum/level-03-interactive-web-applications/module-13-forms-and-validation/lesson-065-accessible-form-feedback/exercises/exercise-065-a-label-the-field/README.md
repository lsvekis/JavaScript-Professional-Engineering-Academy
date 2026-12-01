# exercise-065-a: A field without a label

Type A (explore and modify) · Lesson 65: Accessible form feedback

## Objective

Connect a label to its field.

## Instructions

1. Predict, then run.
2. Connect the label to the input from JavaScript by setting the label's `htmlFor` to the input's id.
3. Press **Run Tests**.

## Sample input

the label and input

## Expected output

```text
1
```

## Hints

1. A label is connected with for="id".
2. In JavaScript the property is htmlFor.
3. document.querySelector("label").htmlFor = "postcode";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
