# Offline-First Notes Application: AI development prompts

Each prompt states context, task, constraints, expected behaviour and how to test the answer. Paste into the AI assistant you use, then verify every suggestion by running the tests.

## Prompt 1

```text
Context: I am building the academy's Offline-First Notes. Task: explain why my sync only clears the outbox after the push succeeds. Constraints: explain the idea and point to the line that matters; do not write the whole solution. Expected behaviour: I can finish the stage myself. Testing: suggest two inputs that would show whether my code is right.
```

## Prompt 2

```text
Context: My Offline-First Notes passes the visible tests. Task: check my compactOutbox for a note that is created and deleted while offline. Constraints: do not rewrite my code; list issues in order of importance. Expected behaviour: I understand each issue and can fix it. Testing: give one test case per issue.
```

## Prompt 3

```text
Context: I finished the Offline-First Notes. Task: help me plan this extension: replace the fake server with a real HTTP API. Constraints: keep the logic file free of page code; existing tests must still pass. Expected behaviour: a short plan with the functions to add or change. Testing: describe the new tests I should write first.
```
