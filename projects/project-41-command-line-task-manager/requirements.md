# Command-Line Task Manager: requirements

## Problem

Command-line tools are how developers automate their work. A good one parses its arguments carefully, prints helpful usage messages, returns a non-zero exit code when something goes wrong, and keeps its data in a plain file. Writing the commands as pure functions and passing the file system in makes every command testable without touching the disk.

## User stories

- As a developer, I want to add a task without leaving the terminal.
- As a developer, I want scripts to know when a command failed.
- As a user, I want my tasks in a readable JSON file.

## Functional requirements

1. Parse arguments: positional words, --key value options and --flag switches.
2. add "text" [--priority low|normal|high] [--due YYYY-MM-DD] with validation and usage messages.
3. list shows open tasks sorted by priority (high first) then id; --all includes done tasks; --priority filters.
4. done <id> and remove <id>; an unknown id prints 'No task with id 9' and exits with code 1.
5. stats prints 'n tasks: n open, n done'.
6. Tasks live in tasks.json; a missing file means no tasks; a broken file is reported, never overwritten.
7. help lists the commands; an unknown command exits with code 1.

## Acceptance criteria

- [ ] add "Write report" --priority high prints 'Added task 3: Write report'.
- [ ] list prints '[ ] 3 Write report (high)' before normal tasks.
- [ ] done 9 prints 'No task with id 9' with exit code 1.
- [ ] A broken tasks.json prints 'tasks.json is not valid JSON. Fix or delete it.'
