# Lesson 68: Local storage and session storage

Level 3 (Interactive Web Applications) · Module 14: State and Persistence · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-068-local-storage-and-session-storage/

## Objective

Save and load data with localStorage and sessionStorage, handle missing and invalid values, and know the limits of browser storage.

## Prerequisites

- Lesson 67: Rendering interfaces from state

## Summary

- localStorage keeps strings across reloads; sessionStorage lasts for one tab.
- getItem returns null for missing keys.
- Convert values on read; booleans and numbers come back as strings.
- Storage can fail and is readable by your scripts: handle errors and never store secrets.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-068-01 | Remembering a setting | browser page | `examples/ex-068-01-save-theme.js`, `examples/ex-068-01-save-theme.html`, `examples/ex-068-01-save-theme.css` |
| ex-068-02 | Everything is a string | browser page | `examples/ex-068-02-strings-only.js`, `examples/ex-068-02-strings-only.html` |
| ex-068-03 | Storage can fail | browser page | `examples/ex-068-03-safe-access.js`, `examples/ex-068-03-safe-access.html` |
| ex-068-04 | sessionStorage versus localStorage | browser page | `examples/ex-068-04-session-vs-local.js`, `examples/ex-068-04-session-vs-local.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-068-a** (type A): The counter shows 11 · `exercises/exercise-068-a-counter-string/`
- **exercise-068-b** (type B): Save a draft · `exercises/exercise-068-b-save-draft/`
- **exercise-068-c** (type C): A settings helper · `exercises/exercise-068-c-settings-store/`

## Debugging investigation

`debugging/debug-068-null-name-greeting/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
