# exercise-063-b: Explain the problem

Type B (complete the implementation) · Lesson 63: Native browser validation

## Objective

Map validity flags to messages.

## Instructions

1. Complete `problem(field)` using `field.validity`.
2. Return `Required`, `Too small`, `Too big`, or `OK`.
3. Press **Run Tests**.

## Sample input

"", 0, 11, 4

## Expected output

```text
Required
Too small
Too big
OK
```

## Hints

1. validity.valueMissing
2. validity.rangeUnderflow and rangeOverflow
3. Check them in order and return "OK" at the end.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
