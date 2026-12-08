# Lesson 131: Observer and publish-subscribe patterns

Level 6 (Application Development Mastery) · Module 27: Advanced Engineering Patterns · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-131-observer-and-publish-subscribe-patterns/

## Objective

Use the observer and publish-subscribe patterns: subscribe and unsubscribe listeners, publish events with data, keep publishers and subscribers decoupled, and avoid leaks and ordering surprises.

## Prerequisites

- Lesson 130: Planning implementation milestones
- Lesson 91: ES module imports and exports

## Summary

- Observers subscribe to a subject; the subject calls them on change.
- Publish-subscribe routes named events through a bus.
- Always support unsubscribing to avoid leaks.
- Isolate listener errors and use events for notifications.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-131-01 | A subject with observers | console | `examples/ex-131-01-subject.js` |
| ex-131-02 | An event bus | console | `examples/ex-131-02-bus.js` |
| ex-131-03 | Isolating a failing listener | console | `examples/ex-131-03-isolate.js` |
| ex-131-04 | Using the built-in EventTarget | console | `examples/ex-131-04-event-target.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-131-a** (type A): The listener that never leaves · `exercises/exercise-131-a-leaky-listener/`
- **exercise-131-b** (type B): Subscribe once · `exercises/exercise-131-b-once/`
- **exercise-131-c** (type C): A documented event bus · `exercises/exercise-131-c-typed-bus/`

## Debugging investigation

`debugging/debug-131-skipped-listener/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
