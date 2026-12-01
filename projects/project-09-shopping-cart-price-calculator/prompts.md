# Shopping Cart Price Calculator: AI development prompts

Each prompt states context, task, constraints, expected behaviour and how to test the answer. Paste into the AI assistant you use, then verify every suggestion by running the tests.

## Prompt 1

```text
Context: I am building the academy's Shopping Cart (Stage 8, validation). Task: review my parseQuantity function for edge cases. Constraints: do not rewrite the function; list inputs I have not handled and the output each should produce. Expected behaviour: whole numbers 0–99 accepted, everything else rejected with a message. Testing: give each edge case as a test I can add to tests.json.
```

## Prompt 2

```text
Context: My cart total is $0.01 off for some carts. Task: help me find where rounding happens and whether it is applied consistently. Constraints: ask for my totals() function before suggesting changes. Expected behaviour: all amounts rounded to cents once per step. Testing: suggest two carts that would expose the problem.
```

## Prompt 3

```text
Context: I want to add BULK20 (20% off when the subtotal is at least $100). Task: help me plan the change with tests first. Constraints: keep cart.js free of DOM code; existing tests must still pass. Expected behaviour: boundary at exactly $100. Testing: list the tests to write before the implementation.
```
