// app.js · draws the results, waits for typing to pause, cancels stale searches and handles the keyboard. You write this file.

const $ = (id) => document.querySelector("#" + id);
let results = [];
let active = -1;
let controller = null;
let searchService = null;
let searches = 0;   // searches started (to see the debounce working)
let cancelled = 0;  // searches aborted because a newer one started
let ready = Promise.resolve();

// Draws the results for a query.
function renderResults(list, query) {
  // TODO (stage 1): one <li role='option' id='opt-<id>' aria-selected='false'> per item with the title and ' · author', each built from highlightParts (text nodes and <mark>s); #status '<n> result(s) for “q”' / 'No results for “q”' / '' for an empty query
}

// Runs one search, cancelling the one before it.
async function search(query) {
  // TODO (stage 2): abort the previous controller (count it in cancelled), make a new one, searches++, await the service, renderResults; ignore AbortError
}

// Searches when typing pauses.
function bindInput() {
  // TODO (stage 2): input: an empty box cancels and clears; otherwise a debounced (150 ms) call sets ready = search(value)
}

// Keyboard support for the listbox.
function bindKeys() {
  // TODO (stage 3): keydown on #q: arrows/Home/End move active with moveSelection, update aria-selected and aria-activedescendant (preventDefault); Enter shows 'Selected: <title>' in #chosen
}

bindInput();
bindKeys();
