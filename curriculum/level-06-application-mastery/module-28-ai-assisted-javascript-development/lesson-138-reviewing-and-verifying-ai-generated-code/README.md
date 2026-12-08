# Lesson 138: Reviewing and verifying AI-generated code

Level 6 (Application Development Mastery) · Module 28: AI-Assisted JavaScript Development · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-138-reviewing-and-verifying-ai-generated-code/

## Objective

Review and verify AI-generated code: read it critically, write tests from the requirements (not from the code), probe edge cases, check security and performance risks, and compare against a trusted reference.

## Prerequisites

- Lesson 137: Creating precise development prompts
- Lesson 116: Unit testing

## Summary

- Read generated code critically; neat is not correct.
- Test from requirements, including edge cases.
- Compare with references and check properties on many inputs.
- Scan for risky patterns and verify dependencies.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-138-01 | Get code from the practice assistant and test it | console | `examples/ex-138-01-fetch-code.js` |
| ex-138-02 | Scanning for risky patterns | console | `examples/ex-138-02-risk-scan.js` |
| ex-138-03 | Checking against a reference implementation | console | `examples/ex-138-03-reference.js` |
| ex-138-04 | Property checks with generated inputs | console | `examples/ex-138-04-property.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-138-a** (type A): The test that agrees with the bug · `exercises/exercise-138-a-test-agrees/`
- **exercise-138-b** (type B): Edge-case table · `exercises/exercise-138-b-edge-cases/`
- **exercise-138-c** (type C): An AI code review report · `exercises/exercise-138-c-review-report/`

## Debugging investigation

`debugging/debug-138-skipped-first/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
