# Lesson 93: Dependency management

Level 4 (Advanced JavaScript) · Module 19: Modules and Application Architecture · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-093-dependency-management/

## Objective

Read package.json, explain dependencies and devDependencies, interpret semantic versioning ranges, and understand lockfiles, installs and audits.

## Prerequisites

- Lesson 92: Organizing multi-file applications

## Summary

- package.json lists scripts, dependencies and devDependencies.
- Semantic versions are MAJOR.MINOR.PATCH.
- ^ allows minor updates, ~ only patches.
- Commit the lockfile, audit regularly and add dependencies with care.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-093-01 | Reading a version | console | `examples/ex-093-01-semver-parse.js` |
| ex-093-02 | Which versions does a range accept? | console | `examples/ex-093-02-ranges.js` |
| ex-093-03 | Transitive dependencies | console | `examples/ex-093-03-tree.js` |
| ex-093-04 | An audit report | console | `examples/ex-093-04-audit.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-093-a** (type A): The newest version is wrong · `exercises/exercise-093-a-string-version-compare/`
- **exercise-093-b** (type B): Does the update fit the range? · `exercises/exercise-093-b-caret-check/`
- **exercise-093-c** (type C): An npm outdated report · `exercises/exercise-093-c-outdated-report/`

## Debugging investigation

`debugging/debug-093-dev-dependency-at-runtime/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
