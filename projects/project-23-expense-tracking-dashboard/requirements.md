# Expense Tracking Dashboard: requirements

## Problem

A user wants to log daily spending and see at a glance where the money goes and which category is over budget. The form must explain every mistake next to the field, and the dashboard must always agree with the table.

## User stories

- As a user, I want to log a coffee in seconds.
- As a user, I want to see that I spent most on groceries.
- As a user, I want a warning when I go over a budget.

## Functional requirements

1. Validate a new expense: description required, amount above 0, a known category and a date.
2. Show each error next to its field with aria-invalid and move focus to the first invalid field.
3. Render the expense table from state, newest date first, with a delete button.
4. Show the total and a bar per category, as a percentage of the largest category.
5. Warn when a category is over its budget.
6. Save to localStorage and load on start.

## Acceptance criteria

- [ ] The dashboard starts at $187.50 with Groceries the largest bar.
- [ ] Submitting an empty form shows three errors and focuses Description.
- [ ] Adding $50 of Fun pushes Fun over its $40 budget and shows a warning.
