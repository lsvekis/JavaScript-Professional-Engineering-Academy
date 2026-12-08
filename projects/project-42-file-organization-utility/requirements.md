# File Organization Utility: requirements

## Problem

A downloads folder fills up with hundreds of mixed files. A script can sort them, but a careless one overwrites files or moves things you cannot find again. A professional tool shows a plan first (a dry run), skips conflicts, writes a log of what it did and can undo it.

## User stories

- As a user, I want to see the plan before anything moves.
- As a user, I want my existing files never to be overwritten.
- As a user, I want to undo the last run.

## Functional requirements

1. Categorize by extension, ignoring case: images, documents, audio, archives, other; hidden files (starting with .) are left alone.
2. plan [folder] lists every move and a summary without changing anything.
3. apply [folder] creates the subfolders, moves the files, skips any whose target already exists and writes organize-log.json.
4. undo moves the logged files back and deletes the log.
5. A missing folder prints 'Folder not found: <name>' with exit code 1.

## Acceptance criteria

- [ ] plan prints 'inbox/holiday.JPG → inbox/images/holiday.JPG'.
- [ ] apply prints 'Moved 5 files (archives: 1, audio: 1, documents: 1, images: 1, other: 1). Skipped 1: inbox/documents/notes.txt already exists.'
- [ ] undo prints 'Restored 5 files.'
