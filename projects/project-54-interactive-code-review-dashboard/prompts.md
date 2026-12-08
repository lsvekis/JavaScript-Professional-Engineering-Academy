# Interactive Code Review Dashboard: AI development prompts

Each prompt states context, task, constraints, expected behaviour and how to test the answer. Paste into the AI assistant you use, then verify every suggestion by running the tests.

## Prompt 1

```text
Context: I am building the academy's Code Review Dashboard. Task: explain how parseDiff computes the new line numbers. Constraints: explain the idea and point to the line that matters; do not write the whole solution. Expected behaviour: I can finish the stage myself. Testing: suggest two inputs that would show whether my code is right.
```

## Prompt 2

```text
Context: My Code Review Dashboard passes the visible tests. Task: check my review rules for false positives on lines like `a === b`. Constraints: do not rewrite my code; list issues in order of importance. Expected behaviour: I understand each issue and can fix it. Testing: give one test case per issue.
```

## Prompt 3

```text
Context: I finished the Code Review Dashboard. Task: help me plan this extension: add a rule that flags functions longer than 40 added lines. Constraints: keep the logic file free of page code; existing tests must still pass. Expected behaviour: a short plan with the functions to add or change. Testing: describe the new tests I should write first.
```
