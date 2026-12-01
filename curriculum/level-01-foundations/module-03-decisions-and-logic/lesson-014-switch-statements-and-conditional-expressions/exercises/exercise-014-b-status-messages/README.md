# exercise-014-b: Order status messages

Type B (complete the implementation) · Lesson 14: Switch statements and conditional expressions

## Objective

Write a switch with a default.

## Instructions

1. Write the switch that sets `message`.
2. The output must be `Delivered. Enjoy!`.
3. Press **Run Tests**.

## Sample input

status delivered

## Expected output

```text
Delivered. Enjoy!
```

## Hints

1. switch (status) { case "pending": ... }
2. Assign message in each case and break.
3. case "delivered":
  message = "Delivered. Enjoy!";
  break;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
