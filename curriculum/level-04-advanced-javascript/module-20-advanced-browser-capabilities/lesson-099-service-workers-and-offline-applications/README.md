# Lesson 99: Service workers and offline applications

Level 4 (Advanced JavaScript) · Module 20: Advanced Browser Capabilities · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-099-service-workers-and-offline-applications/

## Objective

Explain service workers and offline-first design: the service worker lifecycle, the Cache Storage API, caching strategies, online and offline events, and update handling.

## Prerequisites

- Lesson 85: Network failures, cancellation and retries
- Lesson 97: Web Workers
- Lesson 73: State-driven rendering

## Summary

- Service workers intercept requests and enable offline apps.
- Install caches the shell; activate removes old caches.
- Choose cache first, network first or stale-while-revalidate per resource.
- Queue offline changes and sync on the online event.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-099-01 | A service worker file | browser page | `examples/ex-099-01-lifecycle.js`, `examples/ex-099-01-lifecycle.html` |
| ex-099-02 | Cache first | browser page | `examples/ex-099-02-cache-first.js`, `examples/ex-099-02-cache-first.html` |
| ex-099-03 | Network first with a cache fallback | browser page | `examples/ex-099-03-network-first.js`, `examples/ex-099-03-network-first.html` |
| ex-099-04 | Online and offline events with a queue | browser page | `examples/ex-099-04-online-events.js`, `examples/ex-099-04-online-events.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-099-a** (type A): Caching breaks the response · `exercises/exercise-099-a-body-used/`
- **exercise-099-b** (type B): Delete old cache versions · `exercises/exercise-099-b-cache-cleanup/`
- **exercise-099-c** (type C): Stale while revalidate · `exercises/exercise-099-c-stale-while-revalidate/`

## Debugging investigation

`debugging/debug-099-cached-error-response/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
