# Lesson 103: Git fundamentals

Level 5 (Professional JavaScript Engineering) · Module 21: Professional Development Tools · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-103-git-fundamentals/

## Objective

Use Git's core workflow: the working tree, staging area and commits; status, diff and log; good commit messages; .gitignore; and undoing changes safely.

## Prerequisites

- Lesson 101: Working with VS Code

## Summary

- Git stores snapshots called commits, each linked to its parent.
- git add stages; git commit saves the staged snapshot.
- status, diff and log show what changed and when.
- Ignore secrets and generated files; undo with restore and revert.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-103-01 | Working tree, staging and commits | console | `examples/ex-103-01-model.js` |
| ex-103-02 | History is a chain of parents | console | `examples/ex-103-02-history.js` |
| ex-103-03 | How git diff finds changed lines | console | `examples/ex-103-03-diff.js` |
| ex-103-04 | What .gitignore keeps out | console | `examples/ex-103-04-gitignore.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-103-a** (type A): The fix is not in the commit · `exercises/exercise-103-a-forgot-to-stage/`
- **exercise-103-b** (type B): Check commit messages · `exercises/exercise-103-b-commit-message-check/`
- **exercise-103-c** (type C): Compute git status · `exercises/exercise-103-c-status-report/`

## Debugging investigation

`debugging/debug-103-gitignore-after-commit/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
