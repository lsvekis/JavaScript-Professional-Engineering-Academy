# Personal Workspace Application: requirements

## Problem

Notes, to-dos and bookmarks usually live in three different places. The workspace keeps them in one application with one state object, a store that redraws the page whenever the state changes, keyboard-friendly tabs, search across everything and a way to back up and restore your data.

## User stories

- As a user, I want everything in one place.
- As a keyboard user, I want to switch tabs with the arrow keys.
- As a user, I want to back up my workspace and restore it.

## Functional requirements

1. createStore(initial) returns getState, setState and subscribe (which returns an unsubscribe function); subscribers run only when the state really changes.
2. Three tabs (Notes, Tasks, Links) follow the tabs pattern: aria-selected, tabindex, aria-controls, and arrow keys, Home and End.
3. Add, delete and tick items; links must start with https://; show errors next to each form.
4. A status line counts notes, open tasks and links.
5. Search all items and jump to the right tab from a result.
6. Save after every change; export to JSON and import it back, with clear errors for bad files.

## Acceptance criteria

- [ ] The workspace starts with 2 notes, 1 open task and 1 link.
- [ ] ArrowRight on Tasks selects and focuses Links.
- [ ] 'example.com' as a link is refused with 'Links must start with https://'.
- [ ] Importing '{bad' shows 'That file is not valid JSON.' and changes nothing.
