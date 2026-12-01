# Personal Budget Calculator: requirements

## Problem

A student with a part-time job wants to know whether their wage covers rent, food and transport, how much they could save, and how many months it would take to reach a goal such as a new laptop. Mistyped amounts must be caught.

## User stories

- As a student, I want to see what is left each month after my bills.
- As a saver, I want to know how many months until I can afford my goal.
- As a developer, I want each calculation tested on its own.

## Functional requirements

1. Estimate monthly income from an hourly rate and weekly hours (52 weeks ÷ 12 months), rounded to cents.
2. Add the four expense amounts and show what remains.
3. Show a status: Over budget, Tight (less than 10% of income left) or Healthy.
4. Show the 50/30/20 amounts for needs, wants and savings.
5. Count the months needed to reach a savings goal, or say it is not reachable.
6. Reject empty, non-numeric and negative amounts with a message next to the field.

## Acceptance criteria

- [ ] $18/hour for 20 hours a week gives $1,560.00 of monthly income.
- [ ] Expenses of 700 + 300 + 100 + 150 leave $310.00 and the status Healthy.
- [ ] Saving $310 a month reaches a $1,000 goal in 4 months.
- [ ] An expense of '-5' shows 'Enter an amount of 0 or more.'
