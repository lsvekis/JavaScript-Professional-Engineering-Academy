# exercise-130-c: Plan milestones

Type C (build independently) · Lesson 130: Planning implementation milestones

## Objective

Group ordered tasks into milestones that fit a capacity and report which one each feature lands in.

## Instructions

1. Write `planMilestones(tasks, capacityDays)`.
2. A single task longer than capacity gets its own milestone.
3. Press **Run Tests**.

## Sample input

six tasks, 8 days each

## Expected output

```text
M1 7d skeleton, booking
M2 8d cancel, reminders, waitlist
M3 4d reports
```

## Hints

1. Sort a copy by priority rank, keeping original order for ties (sort is stable).
2. Keep a current milestone object; push it when the next task does not fit.
3. Do not forget to push the last milestone.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
