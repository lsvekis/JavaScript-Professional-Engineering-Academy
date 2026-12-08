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
  results = list;
  active = -1;
  const parts = (text) => highlightParts(text, query).map((p) => (p.mark ? Object.assign(document.createElement("mark"), { textContent: p.text }) : document.createTextNode(p.text)));
  $("results").replaceChildren(...list.map((item) => {
    const li = document.createElement("li");
    li.id = "opt-" + item.id;
    li.setAttribute("role", "option");
    li.setAttribute("aria-selected", "false");
    const by = document.createElement("span");
    by.className = "by";
    by.append(" · ", ...parts(item.author));
    li.append(...parts(item.title), by);
    return li;
  }));
  $("q").setAttribute("aria-expanded", String(list.length > 0));
  $("q").removeAttribute("aria-activedescendant");
  const q = query.trim();
  $("status").textContent = q === "" ? "" : list.length ? list.length + (list.length === 1 ? " result" : " results") + " for “" + q + "”" : "No results for “" + q + "”";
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
