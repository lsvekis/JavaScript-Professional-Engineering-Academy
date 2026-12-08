# Project 38: Offline-First Notes Application

Level 4 (Advanced JavaScript) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-38-offline-first-notes-application/

A notes app that never waits for the network: changes are saved locally and queued in an outbox, the queue is compacted, and sync sends it when you are back online, with a clear status at every step.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Local first | Write every change locally and queue it in an outbox. | browser page |
| 2 | Sync and compaction | Send the queue when online, compacted, and lose nothing when it fails. | browser page |
| 3 | Edit and restore | Edit notes and restore saved state safely. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-38-offline-first-notes-application/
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

- **A failed sync loses changes.** Only clear the outbox after server.push succeeds.
- **Three edits send three changes.** Compact the outbox first: keep the last change per note id.
- **The page breaks after editing localStorage by hand.** restore() must check the shape and fall back to emptyState().

## Extension challenges

1. Listen for the browser's online and offline events instead of the checkbox.
2. Retry a failed sync after 5 seconds.
3. Store notes in IndexedDB instead of localStorage.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
