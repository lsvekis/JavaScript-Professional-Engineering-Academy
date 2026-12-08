# AI-Powered Knowledge Management Application: requirements

## Problem

Knowledge tools are only trusted when answers can be traced back to the notes they came from. That needs links and backlinks to navigate, a search that ranks rare words above common ones, and an answer step that cites sources and is checked: a citation must point at a real source and every sentence must be backed by one. Retrieval decides what the AI sees, so most of the quality comes from ordinary JavaScript.

## User stories

- As a team member, I want to find the right note without knowing its title.
- As a reader, I want to see which notes link to the one I am reading.
- As a team lead, I want AI answers that show where they came from.

## Functional requirements

1. [[Title]] links connect notes by slug; backlinks and missing pages are computed from all notes.
2. Search ranks notes with TF-IDF (title words count twice) and shows a snippet.
3. New notes need a unique title and some text.
4. Questions use the top three search results as numbered sources.
5. Answerers share one interface and fall back in order; the fixture works offline.
6. Answers are verified: at least one citation, every citation matches a source, every sentence has a citation.

## Acceptance criteria

- [ ] The graph line reads '6 notes · 7 links · missing: Testing handbook'.
- [ ] Rollback guide shows backlinks from Deploy checklist and Incident log.
- [ ] Searching 'rollback' lists Rollback guide first.
- [ ] Asking 'What happens when a deploy fails?' gives an answer with [1] citations and 'Checked: every sentence cites a source.'
