# Lesson 52: Selecting elements

Level 3 (Interactive Web Applications) · Module 11: The Document Object Model · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-052-selecting-elements/

## Objective

Select elements with getElementById, querySelector and querySelectorAll using CSS selectors, handle missing elements, and search inside a container.

## Prerequisites

- Lesson 51: Understanding the DOM tree

## Summary

- getElementById takes a bare id; querySelector takes any CSS selector.
- querySelector returns the first match or null.
- querySelectorAll returns a NodeList of all matches.
- Search inside a container to keep queries local.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-052-01 | Three kinds of selector | browser page | `examples/ex-052-01-selectors.js`, `examples/ex-052-01-selectors.html` |
| ex-052-02 | Every match | browser page | `examples/ex-052-02-all-matches.js`, `examples/ex-052-02-all-matches.html` |
| ex-052-03 | When nothing matches | browser page | `examples/ex-052-03-missing.js`, `examples/ex-052-03-missing.html` |
| ex-052-04 | Search inside a container | browser page | `examples/ex-052-04-scoped.js`, `examples/ex-052-04-scoped.html` |
| ex-052-05 | NodeList to array | browser page | `examples/ex-052-05-to-array.js`, `examples/ex-052-05-to-array.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-052-a** (type A): Fix the selector · `exercises/exercise-052-a-fix-selector/`
- **exercise-052-b** (type B): Sum the prices · `exercises/exercise-052-b-sum-prices/`
- **exercise-052-c** (type C): Query helpers · `exercises/exercise-052-c-query-helpers/`

## Debugging investigation

`debugging/debug-052-only-first-price-discounted/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
