# Project 50: Professional REST API and Client Application

Level 5 (Professional JavaScript Engineering) · node · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-50-professional-rest-api-and-client-application/

The Level 5 capstone: a complete API and its client. The API has a middleware pipeline (error boundary, request log, JSON parsing), bearer-token authentication, role-based permissions, validation and correct status codes; the client signs in, lists, filters, creates and deletes projects and turns 401, 403 and 422 responses into clear messages. node server.js serves both.

> Runs in Node.js 18 or later: `node server.js`, then open http://localhost:3000. The tokens are fictional practice values.

## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Middleware and authentication | Chain middleware and protect routes with tokens and roles. | browser page |
| 2 | Validation and storage | Validate projects and keep them in a store. | browser page |
| 3 | The API and its client | Assemble the pipeline and build the client that uses it. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-50-professional-rest-api-and-client-application/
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

- **Everything is 401 in the browser.** The token travels in the Authorization header as 'Bearer token-ada'; check the header name in api().
- **A viewer can delete.** Put requireRole('admin') in the DELETE route's middleware list.
- **Internal error text reaches the client.** The error boundary logs e.message and answers with a generic message.

## Extension challenges

1. Add a rate limit middleware (from Project 48) to the pipeline.
2. Store projects in a JSON file with the database layer from Project 46.
3. Add an audit endpoint, admin only, that returns the log.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
