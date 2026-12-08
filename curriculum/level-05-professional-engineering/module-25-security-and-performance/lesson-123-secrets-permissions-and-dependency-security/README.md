# Lesson 123: Secrets, permissions and dependency security

Level 5 (Professional JavaScript Engineering) · Module 25: Security and Performance · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-123-secrets-permissions-and-dependency-security/

## Objective

Keep secrets out of code and logs, apply least privilege, assess and update dependencies, read audit results, and use lock files and integrity checks.

## Prerequisites

- Lesson 122: Cross-site scripting and unsafe DOM operations
- Lesson 109: Environment variables and configuration

## Summary

- Secrets live outside code; leaked ones must be rotated.
- Apply least privilege to users, keys and services.
- Lock, audit and update dependencies thoughtfully.
- Pin third-party scripts with integrity hashes.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-123-01 | Scanning for secrets | console | `examples/ex-123-01-secret-scan.js` |
| ex-123-02 | Least privilege for API keys | console | `examples/ex-123-02-least-privilege.js` |
| ex-123-03 | Reading an audit report | console | `examples/ex-123-03-audit.js` |
| ex-123-04 | Subresource Integrity | console | `examples/ex-123-04-integrity.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-123-a** (type A): Keep secrets out of logs · `exercises/exercise-123-a-mask-log/`
- **exercise-123-b** (type B): Is the installed version vulnerable? · `exercises/exercise-123-b-semver-check/`
- **exercise-123-c** (type C): A dependency policy check · `exercises/exercise-123-c-dependency-policy/`

## Debugging investigation

`debugging/debug-123-scope-wildcard/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
