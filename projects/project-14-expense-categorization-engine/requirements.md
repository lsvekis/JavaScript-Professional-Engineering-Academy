# Expense Categorization Engine: requirements

## Problem

Exported bank statements only have a description and an amount. A user wants every transaction tagged with a category using simple keyword rules they can add to, totals per category and per month, and a list of transactions no rule matched yet.

## User stories

- As a user, I want to see how much I spent on groceries.
- As a user, I want to add a rule for 'streamly' and see it categorised straight away.
- As a developer, I want the rules to be data, not if statements.

## Functional requirements

1. Categorise a description with the first rule whose keyword it contains (ignoring capitals), or 'Uncategorised'.
2. Tag every transaction with a category without changing the originals.
3. Total amounts per category and per month (YYYY-MM), rounded to cents.
4. Sort categories by total and take the top N.
5. List uncategorised transactions.
6. Add a rule, refusing empty or duplicate keywords.

## Acceptance criteria

- [ ] Groceries total $105.50.
- [ ] September totals $223.24 and October $98.95.
- [ ] Adding the rule 'streamly' → 'Subscriptions' leaves only 'Bookshop on Elm' uncategorised.
