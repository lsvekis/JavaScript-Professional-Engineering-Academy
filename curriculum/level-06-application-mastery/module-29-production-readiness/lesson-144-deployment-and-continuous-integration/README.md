# Lesson 144: Deployment and continuous integration

Level 6 (Application Development Mastery) · Module 29: Production Readiness · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-144-deployment-and-continuous-integration/

## Objective

Deploy with confidence: build once and promote through environments, run CI checks as gates, validate configuration at start-up, use health checks, gradual rollouts and feature flags, and roll back quickly.

## Prerequisites

- Lesson 143: Build tools and production bundles
- Lesson 120: Regression testing and continuous integration

## Summary

- CI checks every change; CD ships what passes.
- Build once and promote the same artefact.
- Validate configuration and expose health checks.
- Roll out gradually with flags, canaries and fast rollback.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-144-01 | Validate configuration at start-up | console | `examples/ex-144-01-config.js` |
| ex-144-02 | A health check endpoint | console | `examples/ex-144-02-health.js` |
| ex-144-03 | Feature flags with percentage rollout | console | `examples/ex-144-03-flags.js` |
| ex-144-04 | Automatic rollback on errors | console | `examples/ex-144-04-rollback.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-144-a** (type A): The configuration in the code · `exercises/exercise-144-a-secret-in-code/`
- **exercise-144-b** (type B): Version bumps from commits · `exercises/exercise-144-b-semver/`
- **exercise-144-c** (type C): A release gate · `exercises/exercise-144-c-release-gate/`

## Debugging investigation

`debugging/debug-144-flag-flapping/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
