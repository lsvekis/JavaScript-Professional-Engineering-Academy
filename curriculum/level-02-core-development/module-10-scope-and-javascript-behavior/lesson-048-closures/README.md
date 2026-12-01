# Lesson 48: Closures

Level 2 (Core JavaScript Development) · Module 10: Scope and JavaScript Behavior · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-048-closures/

## Objective

Create closures that remember variables after their outer function returns, use them for private state and function factories, and avoid the loop closure trap.

## Prerequisites

- Lesson 47: Lexical environments
- Lesson 19: Nested loops and patterns

## Summary

- A closure is a function plus the outer variables it can reach.
- Captured variables stay alive after the outer function returns.
- Each factory call creates separate state.
- Use let in loops that create callbacks.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-048-01 | Independent counters | console | `examples/ex-048-01-counter.js` |
| ex-048-02 | Function factory | console | `examples/ex-048-02-factory.js` |
| ex-048-03 | Private state | console | `examples/ex-048-03-private-wallet.js` |
| ex-048-04 | The loop closure trap | console | `examples/ex-048-04-loop-trap.js` |
| ex-048-05 | Variables, not snapshots | console | `examples/ex-048-05-captures-variable.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-048-a** (type A): Fix the shared counter · `exercises/exercise-048-a-fix-shared-counter/`
- **exercise-048-b** (type B): Greeter factory · `exercises/exercise-048-b-greeter-factory/`
- **exercise-048-c** (type C): Attempt limiter · `exercises/exercise-048-c-rate-limiter/`

## Debugging investigation

`debugging/debug-048-all-buttons-same-index/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
