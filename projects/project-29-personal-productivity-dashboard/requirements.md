# Personal Productivity Dashboard: requirements

## Problem

A personal start page is a good test of component thinking: each widget is a function that returns an element, the dashboard draws whichever widgets are switched on in the chosen order, and settings must load safely even when old or broken data is in storage.

## User stories

- As a user, I want to hide widgets I do not use.
- As a user, I want my most important widget first.
- As a user, I want the page to look the same tomorrow.

## Functional requirements

1. A card(title, body) component returns a labelled <section class="widget">; every widget uses it.
2. Widgets: Today's tasks (with a done summary and checkboxes), Water (0 to 12 glasses), Quote of the day, Focus hours (bars sized by percentage).
3. Settings: a checkbox per widget to show or hide it, and Up/Down buttons to reorder.
4. Save settings, order, water and tasks; on load keep only valid values and fall back to the defaults.

## Acceptance criteria

- [ ] The dashboard starts with Tasks, Water and Quote; Focus hours is hidden.
- [ ] Ticking 'Draft the report' changes '2 of 5 done' to '3 of 5 done'.
- [ ] Moving Quote of the day up puts it second.
- [ ] Saved settings with wrong types are replaced by the defaults.
