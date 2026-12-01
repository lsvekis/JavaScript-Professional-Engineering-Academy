# exercise-025-b: Split the bill

Type B (complete the implementation) · Lesson 25: Combining functions into applications

## Objective

Write and connect two helpers.

## Instructions

1. Write `tipAmount(bill, percent)` returning bill × percent / 100.
2. Write `perPerson(bill, percent, people)` that calls tipAmount and returns (bill + tip) / people.
3. Expected: `23.00`.
4. Press **Run Tests**.

## Sample input

bill 60, 15%, 3 people

## Expected output

```text
23.00
```

## Hints

1. tipAmount(60, 15) is 9.
2. perPerson adds the tip to the bill and divides.
3. const perPerson = (bill, percent, people) => (bill + tipAmount(bill, percent)) / people;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
