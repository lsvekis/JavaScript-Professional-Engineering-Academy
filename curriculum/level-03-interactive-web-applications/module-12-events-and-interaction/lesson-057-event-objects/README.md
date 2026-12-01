# Lesson 57: Event objects

Level 3 (Interactive Web Applications) · Module 12: Events and Interaction · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-057-event-objects/

## Objective

Read the event object (type, target, currentTarget, key, modifier keys) and stop default browser behaviour with preventDefault.

## Prerequisites

- Lesson 56: Event listeners

## Summary

- Listeners receive an event object.
- target is where the event started; currentTarget is where the listener is.
- key and the modifier flags describe keyboard input.
- preventDefault cancels the browser's default action.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-057-01 | target and currentTarget | browser page | `examples/ex-057-01-target-vs-current.js`, `examples/ex-057-01-target-vs-current.html` |
| ex-057-02 | A Ctrl+S shortcut | browser page | `examples/ex-057-02-shortcut.js`, `examples/ex-057-02-shortcut.html` |
| ex-057-03 | Cancelling a link | browser page | `examples/ex-057-03-prevent-link.js`, `examples/ex-057-03-prevent-link.html` |
| ex-057-04 | Reading event details | browser page | `examples/ex-057-04-event-log.js`, `examples/ex-057-04-event-log.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-057-a** (type A): Which button was clicked? · `exercises/exercise-057-a-which-button/`
- **exercise-057-b** (type B): Move with the arrow keys · `exercises/exercise-057-b-arrow-keys/`
- **exercise-057-c** (type C): Confirm external links · `exercises/exercise-057-c-confirm-links/`

## Debugging investigation

`debugging/debug-057-icon-click-loses-id/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
