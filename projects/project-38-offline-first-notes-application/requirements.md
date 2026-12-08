# Offline-First Notes Application: requirements

## Problem

Apps that need the network for every click break on trains, in basements and on bad Wi-Fi. Offline-first apps write to local storage immediately, remember what still has to reach the server, and sync later. The hard parts are keeping the queue small (three edits to one note are one change), reporting honestly what is waiting, and never losing a change when a sync fails.

## User stories

- As a commuter, I want to write notes with no signal.
- As a user, I want to know which changes have not reached the server.
- As a developer, I want a failed sync to lose nothing.

## Functional requirements

1. Add, edit and delete notes; empty text is refused with 'Write something first.'
2. Each change goes into an outbox: { type: 'upsert', note } or { type: 'delete', id }.
3. Before sending, compact the outbox to the last change per note.
4. Sync sends the compacted changes; success empties the outbox ('Synced 2 changes.'), failure keeps it ('Offline: 2 changes waiting.').
5. Turning the connection back on syncs automatically.
6. Save the whole state in localStorage and restore it safely.

## Acceptance criteria

- [ ] Adding a note while offline and pressing Sync shows 'Offline: 2 changes waiting.'
- [ ] Going online shows 'Synced 2 changes.' and '0 waiting'.
- [ ] Editing a note three times queues one change.
