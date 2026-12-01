# Habit Tracking Application: requirements

## Problem

Habits stick when you can see your progress. The tracker shows the last seven days for each habit, lets you tick a day on or off, counts the current streak (which is still alive if today is not ticked yet) and the share of days done.

## User stories

- As a user, I want to tick today with one click.
- As a user, I want to see how long my streak is.
- As a user, I want a missed day to reset the streak.

## Functional requirements

1. Each habit has id, name and days (a sorted array of 'YYYY-MM-DD' dates).
2. Show a grid of the last 7 days ending TODAY; each cell is a toggle button with aria-pressed and a label such as 'Drink water on 2026-03-10'.
3. Streak: consecutive days ending today, or ending yesterday when today is not ticked yet.
4. Completion rate: the percentage of the last 7 days that are ticked, rounded.
5. Summary: 'n of m habits done today'.
6. Add habits (no empty names, no duplicates ignoring capitals), delete habits, and save every change.

## Acceptance criteria

- [ ] Drink water starts with a 4 day streak and 57%.
- [ ] Ticking Read 20 pages today gives it a 3 day streak.
- [ ] Unticking yesterday for Drink water drops its streak to 1 day.
- [ ] Adding 'walk' when 'Walk' exists shows 'You already track that habit.'
