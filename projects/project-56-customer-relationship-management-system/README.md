# Project 56: Customer Relationship Management System

Level 6 (Application Development Mastery) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-56-customer-relationship-management-system/

Manage fictional customers and deals: contacts and deals live in repositories, a CRM service moves deals through the pipeline (lead → qualified → proposal → won or lost) and records history, and reports show the weighted forecast and who needs a follow-up call. 'Today' is a setting, so the follow-up rules can be tested on any date.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Repositories | Store records behind a repository that hands out copies. | browser page |
| 2 | The pipeline service | Put the pipeline rules in a service with an injected clock. | browser page |
| 3 | Reports and follow-ups | Report what the pipeline is worth and who needs a call. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-56-customer-relationship-management-system/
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

- **Changing a deal object changes the stored deal.** The repository must return structuredClone copies.
- **Follow-ups change every day.** Use the injected today, never new Date(), inside followUps.
- **A deal jumps from lead to won.** moveDeal must check canMove before updating.

## Extension challenges

1. Add notes to each deal's history.
2. Swap the repositories for ones that call a REST API; the service should not change.
3. Show the win rate per month from the history.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
