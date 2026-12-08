# Project 40: Multi-Service Data Dashboard

Level 4 (Advanced JavaScript) · browser+external-api · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-40-multi-service-data-dashboard/

The Level 4 capstone: a dashboard built on your own API client. Requests time out, temporary failures are retried with backoff, answers are cached for 30 seconds, and a request log shows whether each answer came from the network, a retry or the cache.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Typed requests | Fetch with a timeout, turn failures into typed errors and show the dashboard. | browser page |
| 2 | Retries with backoff | Retry only the failures that might succeed next time, and show each attempt. | browser page |
| 3 | The client and its cache | Combine everything in an ApiClient with a cache and a log. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-40-multi-service-data-dashboard/
  README.md            this file
  requirements.md      problem, user stories, requirements, acceptance criteria
  architecture.md      layers, files and data flow
  prompts.md           AI development prompts
  project.json         canonical metadata (the website is built from it)
  starter/             where you begin
  checkpoints/         stage-NN-*/starter, complete, tests.json
  solution/            the finished application
  tests/               Node.js unit tests (node --test)
  sample-data/         fictional data used by the project
```

## Troubleshooting

- **A 404 is retried three times.** Retry only TimeoutError and status >= 500; a missing resource will still be missing.
- **The cache never expires in tests.** Pass a now() function and move the fake clock forward.
- **The log can be changed from outside.** Return copies from the log getter; keep the array in a private field.

## Extension challenges

1. Add a circuit breaker: after three failures, stop calling a service for 10 seconds.
2. Show how old each cached answer is.
3. Let the user choose the cache time.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
