# Lesson 50: Understanding execution contexts

Level 2 (Core JavaScript Development) · Module 10: Scope and JavaScript Behavior · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-050-understanding-execution-contexts/

## Objective

Describe execution contexts and the call stack, read a stack trace, trace nested calls, and explain how `this` is set for regular and arrow functions.

## Prerequisites

- Lesson 47: Lexical environments
- Lesson 49: Hoisting and the temporal dead zone
- Lesson 37: Properties, methods and dynamic keys

## Summary

- An execution context holds one call's variables, scope link and this.
- The call stack pushes on call and pops on return.
- Stack traces list active calls, newest first.
- Recursion needs a stopping case; arrows inherit this.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-050-01 | Call stack order | console | `examples/ex-050-01-stack-order.js` |
| ex-050-02 | Measure the stack depth | console | `examples/ex-050-02-depth.js` |
| ex-050-03 | Stack overflow | console | `examples/ex-050-03-stack-overflow.js` |
| ex-050-04 | How this is set | console | `examples/ex-050-04-this-binding.js` |
| ex-050-05 | Each context has its own variables | console | `examples/ex-050-05-context-variables.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-050-a** (type A): Add the stopping case · `exercises/exercise-050-a-add-base-case/`
- **exercise-050-b** (type B): Record the call order · `exercises/exercise-050-b-record-call-order/`
- **exercise-050-c** (type C): Call logger · `exercises/exercise-050-c-call-logger/`

## Debugging investigation

`debugging/debug-050-folder-size-overflows/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
