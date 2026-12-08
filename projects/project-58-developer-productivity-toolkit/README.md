# Project 58: Developer Productivity Toolkit

Level 6 (Application Development Mastery) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-58-developer-productivity-toolkit/

A toolbox of everyday developer utilities in one page: convert identifiers between camelCase, snake_case and friends, encode and decode Base64 (UTF-8 safe), format and sort JSON, test regular expressions and compare text line by line. Tools are plugins in a registry, so the page builds its controls from each tool's description, tools can be chained ('case:snake > base64:encode') and a run can be shared as a code.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | The registry and first tools | Build a registry and let the page build itself from tool descriptions. | browser page |
| 2 | More tools and history | Add three tools without touching the page code, and remember runs. | browser page |
| 3 | Pipelines and sharing | Chain tools and share a run as a code. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-58-developer-productivity-toolkit/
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

- **btoa throws 'characters outside of the Latin1 range'.** Encode to UTF-8 bytes with TextEncoder first.
- **A bad regex freezes the page.** Wrap new RegExp in try/catch and cap the number of matches.
- **A new tool shows no controls.** Give it an options array; the page builds controls only from that description.

## Extension challenges

1. Add a URL encode/decode tool with one register call.
2. Add a 'timestamp' tool that converts between ISO dates and Unix time.
3. Save favourite pipelines in localStorage.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
