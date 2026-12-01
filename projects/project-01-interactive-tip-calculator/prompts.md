# Interactive Tip Calculator: AI development prompts

Each prompt states context, task, constraints, expected behaviour and how to test the answer. Paste into the AI assistant you use, then verify every suggestion by running the tests.

## Prompt 1

```text
Context: I am completing the academy's Tip Calculator, stage 2. Task: explain why splitAmount(89.1, 1) can return 89.11 without Math.round. Constraints: explain floating point in plain language; do not rewrite my function. Expected behaviour: I can explain the bug and fix it myself. Testing: suggest two more totals that would expose it.
```

## Prompt 2

```text
Context: My validateInputs function passes the visible tests. Task: list boundary inputs I should test for bill, tip and people. Constraints: do not write the implementation. Expected behaviour: every rule is tested just inside and just outside its limit. Testing: give each case as input and expected ok value.
```

## Prompt 3

```text
Context: I want to add preset tip buttons. Task: help me plan the change. Constraints: keep tip.js free of page code; existing tests must pass. Expected behaviour: a button fills the tip field and recalculates. Testing: describe an acceptance test for one button.
```
