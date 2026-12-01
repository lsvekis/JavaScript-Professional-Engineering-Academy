# exercise-012-c: Library access rules

Type C (build independently) · Lesson 12: Logical operators

## Objective

Translate three sentences into logical expressions.

## Instructions

1. `canBorrow`: has a card AND owes no fines.
2. `canEnterAlone`: age at least 16 OR accompanied by a parent.
3. `mustPay`: NOT (fines equal 0).
4. Print `true false false` in one console.log.
5. Press **Run Tests**.

## Sample input

age 15, card yes, parent no, fines 0

## Expected output

```text
true false false
```

## Hints

1. Each sentence becomes one const.
2. OR is ||; at least is >=.
3. const mustPay = !(finesOwed === 0);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
