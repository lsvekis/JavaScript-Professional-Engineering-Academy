# Project 46: Database-Backed Contact Manager

Level 5 (Professional JavaScript Engineering) · node · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-46-database-backed-contact-manager/

A contact manager built the way back-end services are: validation, a JSON-file database with read-modify-write updates, a repository for the queries and a service for the business rules (no duplicate emails), driven from the command line.

> Runs in Node.js 18 or later: `node cli.js add "Dana Lee" dana@example.com`.

## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Validate contacts | Check and clean contact data before it is stored. | browser page |
| 2 | Database and repository | Store contacts in a JSON file and put every query in a repository. | browser page |
| 3 | Service and commands | Add the business rules and the commands. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-46-database-backed-contact-manager/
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

- **Two quick adds lose one contact.** Use db.update so each change reads the latest file before writing.
- **ADA@example.com slips past the duplicate check.** Store and compare emails in lower case.
- **The service reads the file itself.** Only the database layer touches fs; the service talks to the repository.

## Extension challenges

1. Add an edit <id> command that re-validates.
2. Swap createJsonDb for SQLite (node:sqlite) without changing the service.
3. Export contacts to CSV.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
