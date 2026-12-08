# File Organization Utility: AI development prompts

Each prompt states context, task, constraints, expected behaviour and how to test the answer. Paste into the AI assistant you use, then verify every suggestion by running the tests.

## Prompt 1

```text
Context: I am building the academy's File Organization Utility. Task: explain why my tool plans first and how applyMoves avoids overwriting. Constraints: explain the idea and point to the line that matters; do not write the whole solution. Expected behaviour: I can finish the stage myself. Testing: suggest two inputs that would show whether my code is right.
```

## Prompt 2

```text
Context: My File Organization Utility passes the visible tests. Task: check my runCli for any path where files could be lost. Constraints: do not rewrite my code; list issues in order of importance. Expected behaviour: I understand each issue and can fix it. Testing: give one test case per issue.
```

## Prompt 3

```text
Context: I finished the File Organization Utility. Task: help me plan this extension: add a --by-date option. Constraints: keep the logic file free of page code; existing tests must still pass. Expected behaviour: a short plan with the functions to add or change. Testing: describe the new tests I should write first.
```
