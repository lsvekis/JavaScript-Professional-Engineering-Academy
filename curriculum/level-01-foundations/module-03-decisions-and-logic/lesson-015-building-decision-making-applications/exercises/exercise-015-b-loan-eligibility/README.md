# exercise-015-b: Library e-book loan

Type B (complete the implementation) · Lesson 15: Building decision-making applications

## Objective

Complete a decision with several named rules.

## Instructions

1. Create `underLimit` (activeLoans below MAX_LOANS) and `noFines` (finesOwed is 0).
2. Set `decision`: account not active → `Account inactive`; fines → `Pay fines first`; at the limit → `Loan limit reached`; otherwise `Loan approved`.
3. For the given values the output is `Pay fines first`.
4. Press **Run Tests**.

## Sample input

3 loans, active, fines 2

## Expected output

```text
Pay fines first
```

## Hints

1. Check the most serious problem first.
2. Use if / else if / else with the named booleans.
3. if (!accountActive) { decision = "Account inactive"; } else if (!noFines) { ... }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
