# Lesson 122: Cross-site scripting and unsafe DOM operations

Level 5 (Professional JavaScript Engineering) · Module 25: Security and Performance · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-122-cross-site-scripting-and-unsafe-dom-operations/

## Objective

Recognise cross-site scripting (XSS), use safe DOM APIs (textContent, createElement, setAttribute with validated URLs), sanitise HTML when it is truly needed, and apply Content Security Policy.

## Prerequisites

- Lesson 121: Input validation and output encoding
- Lesson 55: Updating styles, attributes and classes

## Summary

- XSS runs attacker script in your users' browsers.
- Use textContent and createElement for untrusted data.
- Validate URLs: only http(s).
- Sanitise rich HTML with a proven library and add a CSP.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-122-01 | textContent versus innerHTML | browser page | `examples/ex-122-01-text-vs-html.js`, `examples/ex-122-01-text-vs-html.html` |
| ex-122-02 | Safe links from user URLs | browser page | `examples/ex-122-02-safe-link.js`, `examples/ex-122-02-safe-link.html` |
| ex-122-03 | Rendering a list safely | browser page | `examples/ex-122-03-template-safe.js`, `examples/ex-122-03-template-safe.html` |
| ex-122-04 | How sanitisers work | browser page | `examples/ex-122-04-allow-list-sanitiser.js`, `examples/ex-122-04-allow-list-sanitiser.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-122-a** (type A): Replace innerHTML · `exercises/exercise-122-a-fix-innerhtml/`
- **exercise-122-b** (type B): A safe profile card · `exercises/exercise-122-b-safe-card/`
- **exercise-122-c** (type C): Scan code for XSS sinks · `exercises/exercise-122-c-find-sinks/`

## Debugging investigation

`debugging/debug-122-href-javascript/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
