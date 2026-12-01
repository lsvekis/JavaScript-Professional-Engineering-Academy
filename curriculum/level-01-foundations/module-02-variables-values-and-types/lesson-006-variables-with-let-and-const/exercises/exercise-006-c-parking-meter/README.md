# exercise-006-c: Parking meter

Type C (build independently) · Lesson 6: Variables with let and const

## Objective

Design variables for a small calculation from a description.

## Instructions

1. Create a const `ratePerHour` (2.5) and a let `hours` (3).
2. Extend the stay by reassigning `hours` (add 2).
3. Print `Hours: 5` and `Cost: 12.5`, calculated from the variables.
4. Press **Run Tests**.

## Sample input

rate 2.5, 3 hours + 2 hours

## Expected output

```text
Hours: 5
Cost: 12.5
```

## Hints

1. The rate never changes; the hours do.
2. Use `hours += 2;` to extend the stay, then multiply.
3. const ratePerHour = 2.5;
let hours = 3;
hours += 2;
console.log("Cost:", hours * ratePerHour);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
