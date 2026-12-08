# Project 41: Command-Line Task Manager

Level 5 (Professional JavaScript Engineering) · node · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-41-command-line-task-manager/

A to-do manager you drive from the terminal: node cli.js add "Write report" --priority high --due 2026-03-12, list, done, remove and stats, saved in tasks.json, with clear usage messages and exit codes.

> Runs in Node.js 18 or later: `node cli.js help`. The website runs the same commands in a browser terminal.

## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Parse the arguments | Turn the words after node cli.js into positional arguments and options, and format tasks. | browser page |
| 2 | Commands as pure functions | Apply add, list, done, remove, stats and help to a list of tasks. | browser page |
| 3 | Save to tasks.json | Load and save tasks.json through the file system that is passed in. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-41-command-line-task-manager/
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

- **node cli.js prints nothing.** runCli returns the lines; cli.js prints them. Check that every command returns output.
- **A typo in tasks.json wipes my tasks.** Only treat ENOENT as 'no tasks'. Any other error must stop before writing.
- **Scripts think a failed command worked.** Return code 1; cli.js puts it in process.exitCode.

## Extension challenges

1. Add an edit <id> "new text" command.
2. Add --json to list for machine-readable output.
3. Read the file name from an environment variable TASKS_FILE.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
