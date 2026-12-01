// app.js · renders the tabs, panels, search and import/export from the store. You write this file.

const STORAGE_KEY = "jspa-workspace";
const $ = (id) => document.querySelector("#" + id);

// Draws the tab states.
function renderTabs(state) {
  for (const kind of TABS) {
    const selected = state.tab === kind;
    $("tab-" + kind).setAttribute("aria-selected", String(selected));
    $("tab-" + kind).tabIndex = selected ? 0 : -1;
    $("panel-" + kind).hidden = !selected;
  }
}

// Connects the tabs: clicks and the arrow keys.
function bindTabs() {
  $("tablist").addEventListener("click", (event) => {
    const tab = event.target.closest("[role=tab]");
    if (tab) store.setState(selectTab(store.getState(), tab.id.replace("tab-", "")));
  });
  $("tablist").addEventListener("keydown", (event) => {
    const current = store.getState().tab;
    const next = nextTab(current, event.key);
    if (next === current && !["Home", "End"].includes(event.key)) return;
    event.preventDefault();
    store.setState(selectTab(store.getState(), next));
    $("tab-" + next).focus();
  });
}

// Draws the three lists and the status line.
function renderPanels(state) {
  for (const kind of TABS) {
    $(kind + "-list").replaceChildren(...state[kind].map((item) => {
      const li = document.createElement("li");
      let content;
      if (kind === "tasks") {
        content = document.createElement("label");
        const box = document.createElement("input");
        box.type = "checkbox";
        box.checked = item.done;
        box.dataset.id = item.id;
        const span = document.createElement("span");
        span.textContent = " " + item.text;
        span.classList.toggle("done-text", item.done);
        content.append(box, span);
      } else if (kind === "links") {
        content = document.createElement("a");
        content.href = item.text;
        content.target = "_blank";
        content.rel = "noopener";
        content.textContent = item.text;
      } else {
        content = document.createElement("span");
        content.textContent = item.text;
      }
      const del = document.createElement("button");
      del.type = "button";
      del.className = "secondary";
      del.dataset.kind = kind;
      del.dataset.id = item.id;
      del.textContent = "Delete";
      del.setAttribute("aria-label", "Delete " + item.text);
      li.append(content, del);
      return li;
    }));
  }
  $("status").textContent = summary(state);
}

// Connects the forms and lists in all panels.
function bindPanels() {
  $("panels").addEventListener("submit", (event) => {
    event.preventDefault();
    const kind = event.target.dataset.kind;
    const input = $(kind + "-input");
    const r = addItem(store.getState(), kind, input.value);
    $(kind + "-error").textContent = r.error || "";
    input.setAttribute("aria-invalid", String(Boolean(r.error)));
    if (r.error) return;
    input.value = "";
    store.setState(r.state);
  });
  $("panels").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-kind]");
    if (b) store.setState(removeItem(store.getState(), b.dataset.kind, Number(b.dataset.id)));
  });
  $("panels").addEventListener("change", (event) => {
    if (event.target.matches("input[type=checkbox]")) store.setState(toggleTask(store.getState(), Number(event.target.dataset.id)));
  });
}

// Draws the search results.
function renderResults(state) {
  const query = $("search").value;
  const found = search(state, query);
  const items = found.map((r) => {
    const li = document.createElement("li");
    const b = document.createElement("button");
    b.type = "button";
    b.className = "secondary";
    b.dataset.kind = r.kind;
    b.textContent = LABELS[r.kind] + ": " + r.text;
    li.append(b);
    return li;
  });
  if (query.trim() !== "" && items.length === 0) {
    const li = document.createElement("li");
    li.textContent = "No matches.";
    items.push(li);
  }
  $("results").replaceChildren(...items);
}

// Connects the search box and the result buttons.
function bindSearch() {
  $("search").addEventListener("input", () => renderResults(store.getState()));
  $("results").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-kind]");
    if (b) store.setState(selectTab(store.getState(), b.dataset.kind));
  });
}

// Saves the workspace in the export format.
function saveState(state) {
  localStorage.setItem(STORAGE_KEY, exportData(state));
}

// Loads the workspace, or the sample when nothing valid is saved.
function loadState() {
  const r = importData(localStorage.getItem(STORAGE_KEY));
  return r.ok ? r.data : SAMPLE_STATE;
}

// Connects export and import.
function bindBackup() {
  const count = (s) => plural(s.notes.length + s.tasks.length + s.links.length, "item");
  $("export").addEventListener("click", () => {
    $("io-box").value = exportData(store.getState());
    $("io-msg").textContent = "Exported " + count(store.getState()) + ".";
  });
  $("import").addEventListener("click", () => {
    const r = importData($("io-box").value);
    if (!r.ok) {
      $("io-msg").textContent = r.error;
      return;
    }
    store.setState(r.data);
    $("io-msg").textContent = "Imported " + count(r.data) + ".";
  });
}

function render(state) {
  renderTabs(state);
  renderPanels(state);
  renderResults(state);
  saveState(state);
}

const store = createStore(loadState());
store.subscribe(render);
render(store.getState());
bindTabs();
bindPanels();
bindSearch();
bindBackup();
