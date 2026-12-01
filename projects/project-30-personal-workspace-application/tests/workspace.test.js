// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/workspace.js")));
const { LABELS, SAMPLE_STATE, TABS, addItem, createStore, exportData, importData, nextTab, plural, removeItem, search, selectTab, summary, toggleTask } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: The store notifies subscribers", () => {
  same((() => { const s = createStore({ n: 1 }); const seen = []; const off = s.subscribe((st) => seen.push(st.n)); s.setState({ n: 2 }); s.setState(s.getState()); off(); s.setState({ n: 3 }); return [seen, s.getState().n]; })(), [[2], 3]);
});
test("Stage 1: Selecting tabs", () => {
  same([selectTab(SAMPLE_STATE, 'tasks').tab, selectTab(SAMPLE_STATE, 'zzz') === SAMPLE_STATE, SAMPLE_STATE.tab], ["tasks", true, "notes"]);
});
test("Stage 1: Keyboard movement between tabs", () => {
  same([nextTab('links', 'ArrowRight'), nextTab('notes', 'ArrowLeft'), nextTab('tasks', 'Home'), nextTab('notes', 'End'), nextTab('notes', 'a')], ["notes", "links", "notes", "links", "notes"]);
});
test("Stage 2: Adding items", () => {
  same((() => { const r = addItem(SAMPLE_STATE, 'tasks', ' Water plants '); return [r.error, r.state.tasks.at(-1), r.state.nextId, addItem(SAMPLE_STATE, 'notes', 'Hi').state.notes.at(-1)]; })(), [null, {"id": 6, "text": "Water plants", "done": false}, 7, {"id": 6, "text": "Hi"}]);
});
test("Stage 2: Invalid items are refused", () => {
  same([addItem(SAMPLE_STATE, 'notes', '  ').error, addItem(SAMPLE_STATE, 'links', 'example.com').error, addItem(SAMPLE_STATE, 'links', 'example.com').state === SAMPLE_STATE], ["Enter some text.", "Links must start with https://", true]);
});
test("Stage 2: Removing and ticking", () => {
  same([removeItem(SAMPLE_STATE, 'notes', 1).notes.map((n) => n.id), toggleTask(SAMPLE_STATE, 3).tasks[0].done, SAMPLE_STATE.tasks[0].done], [[2], true, false]);
});
test("Stage 2: Status line", () => {
  same([summary(SAMPLE_STATE), summary({ notes: [], tasks: [], links: [] })], ["2 notes, 1 open task, 1 link", "0 notes, 0 open tasks, 0 links"]);
});
test("Stage 3: Searching everything", () => {
  same([search(SAMPLE_STATE, 'BOOK'), search(SAMPLE_STATE, 'mozilla'), search(SAMPLE_STATE, '  ')], [[{"kind": "notes", "id": 2, "text": "Gift list: books, tea"}], [{"kind": "links", "id": 5, "text": "https://developer.mozilla.org"}], []]);
});
test("Stage 3: Results come in tab order", () => {
  same(search(SAMPLE_STATE, 'e').map((r) => r.kind + r.id), ["notes1", "notes2", "tasks3", "links5"]);
});
test("Stage 4: Export format", () => {
  same((() => { const d = JSON.parse(exportData(SAMPLE_STATE)); return [Object.keys(d), d.version, d.tasks.length]; })(), [["version", "notes", "tasks", "links"], 1, 2]);
});
test("Stage 4: Importing an export", () => {
  same((() => { const r = importData(exportData(SAMPLE_STATE)); return [r.ok, r.data.nextId, r.data.tab, r.data.links[0].text]; })(), [true, 6, "notes", "https://developer.mozilla.org"]);
});
test("Stage 4: Bad files are refused", () => {
  same([importData('{bad').error, importData('{"version":1,"notes":"x"}').error, importData(null).ok], ["That file is not valid JSON.", "That file is not a workspace export.", false]);
});
