# Project 32: Public API Explorer

Level 4 (Advanced JavaScript) · browser+external-api · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-32-public-api-explorer/

A small API client in the browser: pick an endpoint, add query parameters, send the request and read the status, headers and JSON body, with a history of recent requests.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Build requests | Turn a path and a query string into a URL and explain status codes. | browser page |
| 2 | Send and read responses | Send the request and show status, header and body without crashing on errors. | browser page |
| 3 | Body shape and history | Describe the body and keep recent requests. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-32-public-api-explorer/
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

- **The body shows [object Object].** Use JSON.stringify(body, null, 2) for objects.
- **A 404 crashes the app.** fetch only rejects on network failure. Check res.ok and show the body either way.
- **The header is null.** Only list endpoints send X-Total-Count; show it only when it is not null.

## Extension challenges

1. Add POST support with a JSON body editor (the practice API accepts POST /todos).
2. Measure and show how long each request took.
3. Export the history as a JSON file.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
