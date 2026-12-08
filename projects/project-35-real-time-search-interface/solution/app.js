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
  if (controller) {
    controller.abort();
  }
  const mine = new AbortController();
  controller = mine;
  searchService = searchService || createSearchService(CATALOG, 200);
  searches++;
  try {
    const list = await searchService(query, mine.signal);
    renderResults(list, query);
  } catch (e) {
    if (e.name === "AbortError") cancelled++;
    else $("status").textContent = "Search failed: " + e.message;
  } finally {
    if (controller === mine) controller = null;
  }
}

// Searches when typing pauses.
function bindInput() {
  const later = debounce((value) => {
    ready = search(value);
  }, 150);
  $("q").addEventListener("input", () => {
    const value = $("q").value;
    if (value.trim() === "") {
      later.cancel();
      renderResults([], "");
    } else {
      later(value);
    }
  });
}

// Keyboard support for the listbox.
function bindKeys() {
  $("q").addEventListener("keydown", (event) => {
    if (["ArrowDown", "ArrowUp", "Home", "End"].includes(event.key) && results.length) {
      event.preventDefault();
      active = moveSelection(active, event.key, results.length);
      [...$("results").children].forEach((li, i) => li.setAttribute("aria-selected", String(i === active)));
      $("q").setAttribute("aria-activedescendant", "opt-" + results[active].id);
    } else if (event.key === "Enter" && active >= 0) {
      event.preventDefault();
      $("chosen").textContent = "Selected: " + results[active].title;
    }
  });
}

bindInput();
bindKeys();
