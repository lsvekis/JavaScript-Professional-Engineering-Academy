# Project 52: Workflow Automation Designer

Level 6 (Application Development Mastery) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-52-workflow-automation-designer/

A no-code automation designer for a fictional help desk: build 'when … then …' rules, run them over five tickets and see who each ticket is assigned to, which tags it got and which rules fired. Rules can be reordered, deleted, exported as JSON and imported again.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Strategies and matching | Build the operators and actions as strategies and match rules against tickets. | browser page |
| 2 | The runner and the builder | Run rules in order, stop when asked, and validate new rules. | browser page |
| 3 | Manage and share rules | Reorder, delete, export and import rules safely. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-52-workflow-automation-designer/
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

- **A later rule does not see an earlier rule's assignee.** Pass the updated record to the next rule, not the original.
- **'amount is more than 100' matches nothing.** Convert both sides with Number() in gt and lt.
- **An imported file breaks the page.** Validate every rule and keep only the valid ones.

## Extension challenges

1. Add a startsWith operator: only makeOperators and the select change.
2. Allow several conditions and actions in the builder.
3. Add a dry-run mode that lists what would change without applying it.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
