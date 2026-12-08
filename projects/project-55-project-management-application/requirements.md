# Project Management Application: requirements

## Problem

A task list becomes a project plan once tasks depend on each other. The plan then needs a valid order (and a clear error for circular dependencies), dates that follow from durations, the chain of tasks that decides the end date, and rules that stop people from marking work done out of order. All of it is graph logic that can be tested without a page.

## User stories

- As a project lead, I want to see which tasks decide the launch date.
- As a team member, I want to know which tasks I can start now.
- As a lead, I want a clear error when the plan cannot be ordered.

## Functional requirements

1. Order tasks so that every task comes after its dependencies; report unknown dependencies and cycles ('Dependency cycle: a → b → a').
2. Schedule each task to start when its last dependency ends, from a start date.
3. Compute slack for each task; zero-slack tasks form the critical path and decide the end date.
4. Status is done, ready (all dependencies done) or blocked.
5. A task can be completed only after its dependencies, and reopened only when nothing after it is done.
6. New tasks are validated (title, 1–60 whole days, known dependencies); the plan is saved.

## Acceptance criteria

- [ ] The plan shows 'Critical path: Write the brief → Design the pages → Build the site → Accessibility review → Launch · 14 days · ends 15 Mar 2026'.
- [ ] Write the content shows '6 days' of slack.
- [ ] Completing Launch first shows 'Finish Accessibility review first.'
- [ ] After completing Write the brief, progress is 12% and Design the pages is ready.
