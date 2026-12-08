# Project 45: REST API for Product Management

Level 5 (Professional JavaScript Engineering) · node · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-45-rest-api-for-product-management/

A product-management REST API: a router with path parameters and 404/405 handling, validation that names every bad field, an in-memory store with filtering and pagination, and correct status codes (200, 201 with Location, 204, 400, 404, 405, 422). node server.js serves it over HTTP.

> Runs in Node.js 18 or later: `node server.js`, then open http://localhost:3000/products or use curl.

## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | The router | Match methods and paths, with parameters, 404 and 405. | browser page |
| 2 | Validation and the store | Validate product data and keep products in a store. | browser page |
| 3 | The request handler | Turn requests into correct responses. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-45-rest-api-for-product-management/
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

- **Every unknown method returns 404.** If the path matches a route with another method, return 405 with Allow.
- **DELETE returns 'null' as the body.** A 204 has no body; leave body undefined so server.js sends nothing.
- **Changing a returned product changes the store.** Return copies ({ ...p }) from the store.

## Extension challenges

1. Add PUT /products/:id that replaces the whole product (all fields required).
2. Add ?sort=price and ?sort=-price.
3. Log each request as 'METHOD path → status in n ms' in server.js.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
