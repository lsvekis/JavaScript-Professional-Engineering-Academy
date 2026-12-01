# Project 11: Contact Management System

Level 2 (Core JavaScript Development) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-11-contact-management-system/

Add, search, sort, group and validate contacts with array methods, without ever changing the original data.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Add, find and remove | Change the list immutably and find contacts. | browser page |
| 2 | Search, sort and group | Search, sort and count contacts with array methods. | browser page |
| 3 | Validate and tidy | Tidy form input and refuse invalid or duplicate contacts. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-11-contact-management-system/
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
  screenshots/         captured from the solution by the browser tests
```

## Troubleshooting

- **Deleting a contact also removes it from data.js's CONTACTS.** That would only happen with splice. Use filter, which returns a new array.
- **Sorting changes the order everywhere.** sort mutates; sort a copy made with [...list].
- **A duplicate with capitals gets through.** Normalize the email to lower case before validating, and compare in lower case in findByEmail.

## Extension challenges

1. Edit a contact in place (a new array with one contact replaced).
2. Mark favourites and show them first.
3. Export the list as CSV text.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
