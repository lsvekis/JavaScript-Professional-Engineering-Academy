# exercise-146-c: A project brief generator

Type C (build independently) · Lesson 146: Selecting a portfolio project

## Objective

Validate a project plan and produce a brief with scope, skills and risks.

## Instructions

1. Write `brief(plan)`.
2. Press **Run Tests**.

## Sample input

one plan

## Expected output

```text
ShiftMate: for volunteer coordinators
Problem: shift rotas live in group chats and get lost
MVP: rota view, sign up, swap shifts (15 days)
Later: SMS reminders
Skills: ui, state, storage, testing
Risk: fewer than 5 skills shown
no MVP features
```

## Hints

1. Check name, user, problem in a loop.
2. Split features with filter on mvp.
3. 15 days fits 3 × 5 = 15, so there is no time risk.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
