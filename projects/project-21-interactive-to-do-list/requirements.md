# Interactive To-Do List: requirements

## Problem

A to-do list is the classic first interactive application because it needs every browser skill at once: rendering a list from data, handling events on items that do not exist yet, a form that rejects empty tasks, filters, and remembering the list between visits.

## User stories

- As a user, I want to add a task and tick it off.
- As a user, I want to see only what is left to do.
- As a user, I want my list to be there when I come back.

## Functional requirements

1. Keep the tasks in a state array; never read the page to find out what the tasks are.
2. Render the list from state, with a checkbox and a delete button per task, and a count of tasks left.
3. Add a task from a form, ignoring empty or whitespace-only text.
4. Complete and delete tasks with one delegated listener on the list.
5. Filter All, Active and Done with buttons that show which filter is on (aria-pressed).
6. Save to localStorage after every change and load on start, falling back to sample tasks when storage is empty or broken.

## Acceptance criteria

- [ ] The page starts with 3 sample tasks and '2 tasks left'.
- [ ] Adding 'Buy stamps' shows 4 tasks and '3 tasks left'.
- [ ] Clicking Done shows only completed tasks.
- [ ] After a change, localStorage holds the list as JSON.
