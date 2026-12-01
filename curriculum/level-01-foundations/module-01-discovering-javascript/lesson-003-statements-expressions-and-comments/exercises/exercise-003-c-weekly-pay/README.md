# exercise-003-c: Weekly pay calculator

Type C (build independently) · Lesson 3: Statements, expressions and comments

## Objective

Combine several expressions to solve a practical calculation.

## Instructions

1. Create constants `hours` (38), `rate` (22) and `overtimeHours` (6).
2. Print `Weekly pay: 836`, `Overtime pay: 198` and `Total pay: 1034`, each calculated from the constants.
3. Add at least one comment that explains the overtime rule.
4. Press **Run Tests**.

## Sample input

hours 38, rate 22, overtimeHours 6

## Expected output

```text
Weekly pay: 836
Overtime pay: 198
Total pay: 1034
```

## Hints

1. Weekly pay is hours times rate. Overtime pay is overtime hours times rate times 1.5.
2. Store each result in its own constant so you can add them for the total.
3. const weekly = hours * rate;
const overtime = overtimeHours * rate * 1.5;
console.log("Total pay:", weekly + ...);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
