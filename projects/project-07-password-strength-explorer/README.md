# Project 7: Password Strength Explorer

Level 1 (JavaScript Foundations) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-07-password-strength-explorer/

Score a password as you type: character checks with loops, a strength label, a common-password check and specific advice.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Character checks | Loop over the characters to find lower-case letters, capitals, digits and symbols. | browser page |
| 2 | Score and label | Combine the checks into a score and a label. | browser page |
| 3 | Common list and advice | Catch common passwords and explain what is missing. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-07-password-strength-explorer/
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

- **'pass' is reported as common.** Search for ',pass,' in ',' + COMMON + ',' so only whole entries match.
- **Spaces count as symbols.** Exclude the space character in hasSymbol.
- **The label never changes.** app.js listens for input events; check assess returns an object with score, label and advice.

## Extension challenges

1. Penalise three identical characters in a row (aaa), with tests.
2. Show a checklist with a tick for each rule.
3. Estimate the number of possible passwords for the character kinds used.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
