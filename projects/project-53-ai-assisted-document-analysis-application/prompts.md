# AI-Assisted Document Analysis Application: AI development prompts

Each prompt states context, task, constraints, expected behaviour and how to test the answer. Paste into the AI assistant you use, then verify every suggestion by running the tests.

## Prompt 1

```text
Context: I am building the academy's AI-Assisted Document Analysis. Task: explain why the provider is injected instead of calling fetch inside analyzeDocument. Constraints: explain the idea and point to the line that matters; do not write the whole solution. Expected behaviour: I can finish the stage myself. Testing: suggest two inputs that would show whether my code is right.
```

## Prompt 2

```text
Context: My AI-Assisted Document Analysis passes the visible tests. Task: check verifySummary for cases it would wrongly accept. Constraints: do not rewrite my code; list issues in order of importance. Expected behaviour: I understand each issue and can fix it. Testing: give one test case per issue.
```

## Prompt 3

```text
Context: I finished the AI-Assisted Document Analysis. Task: help me plan this extension: add a provider that calls my own server endpoint instead of the practice AI. Constraints: keep the logic file free of page code; existing tests must still pass. Expected behaviour: a short plan with the functions to add or change. Testing: describe the new tests I should write first.
```
