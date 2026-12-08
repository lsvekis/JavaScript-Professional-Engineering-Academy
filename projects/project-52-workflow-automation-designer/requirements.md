# Workflow Automation Designer: requirements

## Problem

Automation tools look simple (when this, do that), but they need a careful engine: every operator and action must behave the same way wherever it is used, rules run in order and see each other's changes, a rule can stop the rest, and a rule file from somewhere else must be validated before it is trusted. The strategy pattern keeps each operator and action in one small function, and adding a new one does not touch the runner.

## User stories

- As a help-desk lead, I want routine tickets routed without writing code.
- As a lead, I want to see which rules fired on each ticket.
- As a developer, I want to add an operator without changing the runner.

## Functional requirements

1. Operators equals, notEquals, contains, gt and lt, made by a factory; text comparisons ignore case.
2. Actions tag, assign and priority, made by a factory; actions never change the original ticket.
3. A rule matches when all (or any) of its conditions match.
4. Rules run in order, each one sees earlier changes, and a rule with stop ends the run for that ticket.
5. Rules are validated with readable messages before they are added or imported.
6. Rules can be moved up, deleted, exported as JSON and imported; the rule list is saved.

## Acceptance criteria

- [ ] Running the four starting rules shows '5 tickets · 7 rule matches · 1 stopped early'.
- [ ] T-104 is assigned to On-call and T-102 to Support.
- [ ] A rule with no name shows 'Give the rule a name.'
- [ ] Importing 'hello' shows 'The file is not valid JSON.'
