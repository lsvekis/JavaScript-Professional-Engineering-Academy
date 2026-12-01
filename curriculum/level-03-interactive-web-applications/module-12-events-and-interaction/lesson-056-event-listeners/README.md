# Lesson 56: Event listeners

Level 3 (Interactive Web Applications) · Module 12: Events and Interaction · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-056-event-listeners/

## Objective

Attach event listeners with addEventListener, respond to clicks and key presses, and remove listeners you no longer need.

## Prerequisites

- Lesson 55: Updating styles, attributes and classes
- Lesson 46: Global, function and block scope

## Summary

- Events tell your code that something happened.
- addEventListener registers a function; pass it without calling it.
- Several listeners can run for one event, in registration order.
- Remove listeners with the same function reference, { once: true } or an AbortController.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-056-01 | A click counter | browser page | `examples/ex-056-01-counter-button.js`, `examples/ex-056-01-counter-button.html` |
| ex-056-02 | Two listeners on one button | browser page | `examples/ex-056-02-two-listeners.js`, `examples/ex-056-02-two-listeners.html` |
| ex-056-03 | Removing a listener | browser page | `examples/ex-056-03-remove-listener.js`, `examples/ex-056-03-remove-listener.html` |
| ex-056-04 | Responding to keys | browser page | `examples/ex-056-04-keyboard.js`, `examples/ex-056-04-keyboard.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-056-a** (type A): Pass the function, do not call it · `exercises/exercise-056-a-pass-the-function/`
- **exercise-056-b** (type B): Toggle a menu · `exercises/exercise-056-b-toggle-menu/`
- **exercise-056-c** (type C): Dismiss once · `exercises/exercise-056-c-one-time-banner/`

## Debugging investigation

`debugging/debug-056-listener-never-removed/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
