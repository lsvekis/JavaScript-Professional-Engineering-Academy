// workspace.js · workspace state and a tiny store. Pure functions plus createStore, which keeps the state in a closure and tells subscribers about changes.

const TABS = ["notes", "tasks", "links"];
const LABELS = { notes: "Notes", tasks: "Tasks", links: "Links" };
// Fictional sample workspace. nextId gives every item a unique id across all three lists.
const SAMPLE_STATE = {
  tab: "notes",
  nextId: 6,
  notes: [{ id: 1, text: "Ideas for the newsletter" }, { id: 2, text: "Gift list: books, tea" }],
  tasks: [{ id: 3, text: "Renew library card", done: false }, { id: 4, text: "Back up photos", done: true }],
  links: [{ id: 5, text: "https://developer.mozilla.org" }],
};

const plural = (n, word) => n + " " + word + (n === 1 ? "" : "s");

// A tiny store: one state object, change notifications.
function createStore(initial) {
  let state = initial;
  const listeners = new Set();
  return {
    getState() {
      return state;
    },
    setState(next) {
      if (next === state) return;
      state = next;
      for (const fn of listeners) fn(state);
    },
    subscribe(fn) {
      listeners.add(fn);
      return () => listeners.delete(fn);
    },
  };
}

// Selects a tab.
function selectTab(state, tab) {
  if (!TABS.includes(tab) || state.tab === tab) return state;
  return { ...state, tab };
}

// The tab a key press leads to.
function nextTab(tab, key) {
  const i = TABS.indexOf(tab);
  if (key === "ArrowRight") return TABS[(i + 1) % TABS.length];
  if (key === "ArrowLeft") return TABS[(i - 1 + TABS.length) % TABS.length];
  if (key === "Home") return TABS[0];
  if (key === "End") return TABS[TABS.length - 1];
  return tab;
}

// Adds a note, task or link. Returns { state, error }.
function addItem(state, kind, text) {
  const clean = text.trim();
  if (clean === "") return { state, error: "Enter some text." };
  if (kind === "links" && !clean.startsWith("https://")) return { state, error: "Links must start with https://" };
  const item = kind === "tasks" ? { id: state.nextId, text: clean, done: false } : { id: state.nextId, text: clean };
  return { state: { ...state, [kind]: [...state[kind], item], nextId: state.nextId + 1 }, error: null };
}

// Removes an item from one list.
function removeItem(state, kind, id) {
  return { ...state, [kind]: state[kind].filter((item) => item.id !== id) };
}

// Ticks or unticks a task.
function toggleTask(state, id) {
  return { ...state, tasks: state.tasks.map((t) => (t.id === id ? { ...t, done: !t.done } : t)) };
}

// The status line.
function summary(state) {
  const open = state.tasks.filter((t) => !t.done).length;
  return plural(state.notes.length, "note") + ", " + plural(open, "open task") + ", " + plural(state.links.length, "link");
}

// Searches all three lists.
function search(state, query) {
  const q = query.trim().toLowerCase();
  if (q === "") return [];
  return TABS.flatMap((kind) => state[kind].filter((item) => item.text.toLowerCase().includes(q)).map((item) => ({ kind, id: item.id, text: item.text })));
}

// The workspace as a JSON backup.
function exportData(state) {
  return JSON.stringify({ version: 1, notes: state.notes, tasks: state.tasks, links: state.links }, null, 2);
}

// Reads a JSON backup. Returns { ok: true, data } or { ok: false, error }.
function importData(text) {
  let parsed;
  try {
    parsed = JSON.parse(text);
  } catch (e) {
    return { ok: false, error: "That file is not valid JSON." };
  }
  if (!parsed || parsed.version !== 1 || !TABS.every((k) => Array.isArray(parsed[k]))) {
    return { ok: false, error: "That file is not a workspace export." };
  }
  const ids = TABS.flatMap((k) => parsed[k].map((item) => item.id));
  const data = { tab: "notes", nextId: Math.max(0, ...ids) + 1, notes: parsed.notes, tasks: parsed.tasks, links: parsed.links };
  return { ok: true, data };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { TABS, LABELS, SAMPLE_STATE, plural, createStore, selectTab, nextTab, addItem, removeItem, toggleTask, summary, search, exportData, importData };
}
