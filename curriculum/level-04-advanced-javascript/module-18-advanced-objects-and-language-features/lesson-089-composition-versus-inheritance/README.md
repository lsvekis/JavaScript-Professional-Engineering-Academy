# Lesson 89: Composition versus inheritance

Level 4 (Advanced JavaScript) · Module 18: Advanced Objects and Language Features · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-089-composition-versus-inheritance/

## Objective

Compare inheritance and composition, build objects from small behaviours and collaborating parts, and choose the right tool for a design.

## Prerequisites

- Lesson 87: Classes and constructors
- Lesson 88: Private fields and encapsulation

## Summary

- Inheritance models is-a; composition models has-a and can-do.
- Deep inheritance trees are hard to change.
- Compose objects from small parts and pass collaborators in.
- Use inheritance for shallow, stable relationships.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-089-01 | When the tree stops fitting | console | `examples/ex-089-01-tree-problem.js` |
| ex-089-02 | Composing abilities | console | `examples/ex-089-02-compose.js` |
| ex-089-03 | Delegating to a collaborator | console | `examples/ex-089-03-delegation.js` |
| ex-089-04 | Has-a versus is-a | console | `examples/ex-089-04-has-a.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-089-a** (type A): Every robot says the same name · `exercises/exercise-089-a-shared-self/`
- **exercise-089-b** (type B): Compose a character · `exercises/exercise-089-b-compose-abilities/`
- **exercise-089-c** (type C): A notifier with swappable channels · `exercises/exercise-089-c-notifier/`

## Debugging investigation

`debugging/debug-089-mixin-name-clash/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
