# Lesson 105: npm, package.json and project dependencies

Level 5 (Professional JavaScript Engineering) · Module 21: Professional Development Tools · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-105-npm-package-json-and-project-dependencies/

## Objective

Set up and run JavaScript projects with npm: npm init, scripts and pre/post hooks, npx, the module type and entry points, the engines field and a clean project layout.

## Prerequisites

- Lesson 93: Dependency management
- Lesson 103: Git fundamentals

## Summary

- package.json holds metadata, dependencies and scripts.
- npm run runs scripts, with pre and post hooks.
- type, main, exports and bin control how the package is loaded and run.
- Pin Node with engines and give everyone one check script.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-105-01 | pre and post scripts | console | `examples/ex-105-01-scripts-order.js` |
| ex-105-02 | ESM or CommonJS? | console | `examples/ex-105-02-module-type.js` |
| ex-105-03 | Checking the engines field | console | `examples/ex-105-03-engines.js` |
| ex-105-04 | Scaffolding a project | console | `examples/ex-105-04-project-layout.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-105-a** (type A): npm test says no test specified · `exercises/exercise-105-a-test-script-name/`
- **exercise-105-b** (type B): Validate a package.json · `exercises/exercise-105-b-validate-package/`
- **exercise-105-c** (type C): Run scripts like npm · `exercises/exercise-105-c-script-runner/`

## Debugging investigation

`debugging/debug-105-script-and-chain/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
