# Inventory Management System: AI development prompts

Each prompt states context, task, constraints, expected behaviour and how to test the answer. Paste into the AI assistant you use, then verify every suggestion by running the tests.

## Prompt 1

```text
Context: I am building the academy's Inventory Management System. Task: explain why returning a new snapshot makes undo possible. Constraints: explain the idea and point to the line that matters; do not write the whole solution. Expected behaviour: I can finish the stage myself. Testing: suggest two inputs that would show whether my code is right.
```

## Prompt 2

```text
Context: My Inventory Management System passes the visible tests. Task: check adjustStock and receiveShipment for partial updates or mutation. Constraints: do not rewrite my code; list issues in order of importance. Expected behaviour: I understand each issue and can fix it. Testing: give one test case per issue.
```

## Prompt 3

```text
Context: I finished the Inventory Management System. Task: help me plan this extension: add undo with a history of snapshots. Constraints: keep the logic file free of page code; existing tests must still pass. Expected behaviour: a short plan with the functions to add or change. Testing: describe the new tests I should write first.
```
