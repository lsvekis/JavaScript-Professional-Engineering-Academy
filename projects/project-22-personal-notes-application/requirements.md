# Personal Notes Application: requirements

## Problem

Quick notes end up scattered across sticky notes and chat messages. A simple notes app needs a list sorted by most recently edited, an editor that saves while typing, search across titles and text, and storage so notes survive a reload.

## User stories

- As a writer, I want my latest note at the top.
- As a writer, I want to find a note by any word in it.
- As a writer, I want notes saved without pressing Save.

## Functional requirements

1. Create, update and delete notes immutably; each note has id, title, body and updated time.
2. Sort the list by last update, newest first.
3. Search titles and bodies, ignoring capitals.
4. Select a note to edit it; typing updates the note and the list.
5. Show the word count of the selected note.
6. Save to localStorage and load on start, with sample notes as the fallback.

## Acceptance criteria

- [ ] The list starts with 3 notes, newest first.
- [ ] Typing in the editor moves that note to the top.
- [ ] Searching 'milk' shows only 'Shopping'.
- [ ] New note creates an empty 'Untitled' note and selects it.
