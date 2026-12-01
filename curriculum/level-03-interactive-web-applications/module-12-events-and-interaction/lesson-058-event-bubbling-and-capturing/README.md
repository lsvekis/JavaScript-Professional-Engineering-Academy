# Lesson 58: Event bubbling and capturing

Level 3 (Interactive Web Applications) · Module 12: Events and Interaction · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-058-event-bubbling-and-capturing/

## Objective

Trace how an event travels through capture, target and bubble phases, and control it with stopPropagation and the capture option.

## Prerequisites

- Lesson 57: Event objects

## Summary

- Events travel down (capture), reach the target, then travel up (bubble).
- Ancestors hear events from their descendants.
- { capture: true } runs a listener on the way down.
- stopPropagation stops the journey; prefer target checks where you can.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-058-01 | Bubbling order | browser page | `examples/ex-058-01-bubble-order.js`, `examples/ex-058-01-bubble-order.html` |
| ex-058-02 | Capture runs first | browser page | `examples/ex-058-02-capture-first.js`, `examples/ex-058-02-capture-first.html` |
| ex-058-03 | stopPropagation | browser page | `examples/ex-058-03-stop.js`, `examples/ex-058-03-stop.html` |
| ex-058-04 | Events that do not bubble | browser page | `examples/ex-058-04-non-bubbling.js`, `examples/ex-058-04-non-bubbling.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-058-a** (type A): The row also opens · `exercises/exercise-058-a-row-and-button/`
- **exercise-058-b** (type B): Trace the path · `exercises/exercise-058-b-trace-path/`
- **exercise-058-c** (type C): Close when clicking outside · `exercises/exercise-058-c-close-on-outside/`

## Debugging investigation

`debugging/debug-058-menu-closes-immediately/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
