# Real-Time Search Interface: requirements

## Problem

Searching on every keystroke floods a service and lets slow answers overwrite newer ones. A good search box waits for a pause (debounce), cancels the request it no longer needs (AbortController), ranks results, highlights the match without innerHTML and lets keyboard users move through the results.

## User stories

- As a reader, I want results while I type without the page stuttering.
- As a keyboard user, I want to pick a result without the mouse.
- As an operator, I want fewer wasted requests.

## Functional requirements

1. Match when every word of the query appears in the title or author, ignoring case and extra spaces.
2. Rank: title starts with the query, then title contains it, then author matches; ties by title.
3. Wait 150 ms after typing stops before searching.
4. The search service takes 200 ms and accepts an AbortSignal; a newer search aborts the older one.
5. Highlight matches with <mark> elements built from text parts (no innerHTML).
6. Results are a listbox: ArrowUp/ArrowDown/Home/End move the active option (with aria-activedescendant) and Enter selects it.
7. Announce '2 results for “java”' or 'No results for “…”'.

## Acceptance criteria

- [ ] Typing 'pat' then 'patterns' quickly runs one search and lists 'Patterns for the Web' first.
- [ ] Typing 'ja', pausing, then 'rina' aborts the 'ja' search.
- [ ] ArrowDown, ArrowUp, Enter selects 'Practical Testing'.
