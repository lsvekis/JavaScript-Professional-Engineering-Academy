# Interactive Quiz Game: requirements

## Problem

A study group wants a short quiz to check what they learned this week. Each correct answer scores 10 points plus a bonus for an answer streak, the quiz shows progress, and the end screen gives a percentage and an encouraging message.

## User stories

- As a learner, I want instant feedback on each answer.
- As a learner, I want a final score and a message.
- As a developer, I want the scoring rules tested.

## Functional requirements

1. Check an answer by comparing the chosen option with the correct one.
2. Score 10 points per correct answer plus 2 points for each previous correct answer in the streak (bonus up to 10).
3. Show 'Question 2 of 5' progress.
4. Work out the percentage of the maximum score and a message for it.
5. Move to the next question and end after the last one.
6. Track the current and best streak.

## Acceptance criteria

- [ ] Answering the first question correctly scores 10 and shows Correct!.
- [ ] Two correct answers in a row score 10 + 12 = 22.
- [ ] Five correct answers score 10 + 12 + 14 + 16 + 18 = 70, which is 100% and Outstanding!.
