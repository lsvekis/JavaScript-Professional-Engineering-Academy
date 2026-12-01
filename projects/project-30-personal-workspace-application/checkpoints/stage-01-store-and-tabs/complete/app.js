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
  // TODO (stage 2): rebuild #notes-list, #tasks-list and #links-list (tasks get a checkbox, links an <a>, all a Delete button with data-kind, data-id and aria-label 'Delete text'); set #status to summary(state)
}

// Connects the forms and lists in all panels.
function bindPanels() {
  // TODO (stage 2): delegated listeners on #panels: submit (addItem; show error + aria-invalid or clear and setState), click on Delete (removeItem) and change on a task checkbox (toggleTask)
}

// Draws the search results.
function renderResults(state) {
  // TODO (stage 3): for the #search value: nothing when empty, 'No matches.' when nothing matches, otherwise one <li> per result with a button (data-kind) reading 'Label: text'
}

// Connects the search box and the result buttons.
function bindSearch() {
  // TODO (stage 3): input on #search → renderResults; click on a result button → setState(selectTab(…, kind))
}

// Saves the workspace in the export format.
function saveState(state) {
  // TODO (stage 4): localStorage.setItem(STORAGE_KEY, exportData(state))
}

// Loads the workspace, or the sample when nothing valid is saved.
function loadState() {
  // TODO (stage 4): importData(localStorage.getItem(STORAGE_KEY)); its data when ok, otherwise SAMPLE_STATE
  return SAMPLE_STATE;
}

// Connects export and import.
function bindBackup() {
  // TODO (stage 4): #export fills #io-box with exportData and says 'Exported n items.'; #import runs importData on the box and either shows the error or setState(data) and says 'Imported n items.'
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
