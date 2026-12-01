"""Level 3 projects 21–25. Learners now write the page code too: rendering from state, events,
forms, storage. Pure state functions live in the logic file; app.js holds the DOM code. Built with project_kit."""
from project_kit import sec, prompts

SCOPE = "Level 3 covers the DOM, events, forms, state and storage, so you write both files: the logic file holds pure state functions and app.js renders the state and handles events. Storage in the website's preview is memory-only; the downloaded project uses your browser's real localStorage."

# ---------------------------------------------------------------- Project 21
P21 = dict(
 number=21, level=3, appTitle="Interactive To-Do List", logicFile="todos.js",
 logicIntro="to-do state. Pure functions: each one returns a new list and never touches the page.",
 appIntro="renders the state and handles events. You write this file in Level 3.",
 summary="A to-do list rendered from state: add, complete and delete tasks with event delegation, filter them, and keep them in localStorage.",
 problem="A to-do list is the classic first interactive application because it needs every browser skill at once: rendering a list from data, handling events on items that do not exist yet, a form that rejects empty tasks, filters, and remembering the list between visits.",
 scope=SCOPE,
 requirements=["Keep the tasks in a state array; never read the page to find out what the tasks are.", "Render the list from state, with a checkbox and a delete button per task, and a count of tasks left.", "Add a task from a form, ignoring empty or whitespace-only text.", "Complete and delete tasks with one delegated listener on the list.", "Filter All, Active and Done with buttons that show which filter is on (aria-pressed).", "Save to localStorage after every change and load on start, falling back to sample tasks when storage is empty or broken."],
 userStories=["As a user, I want to add a task and tick it off.", "As a user, I want to see only what is left to do.", "As a user, I want my list to be there when I come back."],
 acceptance=["The page starts with 3 sample tasks and '2 tasks left'.", "Adding 'Buy stamps' shows 4 tasks and '3 tasks left'.", "Clicking Done shows only completed tasks.", "After a change, localStorage holds the list as JSON."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Form, filter buttons, list and count."}, {"name": "State", "file": "todos.js", "role": "Pure functions: add, toggle, remove, filter, count. Your work."}, {"name": "View and events", "file": "app.js", "role": "render(), event listeners, save and load. Your work."}],
 flow="Event → state = addTodo / toggleTodo / removeTodo(state, …) → saveTodos(state) → render() from state and the current filter",
 html='''
<main class="app">
  <h1>To-Do List</h1>
  <form id="todo-form" class="row" novalidate>
    <div class="field" style="flex:1"><label for="todo-text">New task</label><input id="todo-text" autocomplete="off"></div>
    <button type="submit">Add</button>
  </form>
  <div class="row" role="group" aria-label="Filter tasks">
    <button type="button" class="secondary" data-filter="all" aria-pressed="true">All</button>
    <button type="button" class="secondary" data-filter="active" aria-pressed="false">Active</button>
    <button type="button" class="secondary" data-filter="done" aria-pressed="false">Done</button>
  </div>
  <ul id="todo-list" class="list"></ul>
  <p id="count" role="status"></p>
</main>
''',
 css=".done span { text-decoration: line-through; color: #5b6475; }\n[aria-pressed=\"true\"] { background: #2f5bd3; color: #fff; }\n.list li label { flex: 1; display: flex; gap: 8px; align-items: center; }",
 logic=[
  sec(0, "", '''
// Sample tasks shown on the first visit (fictional).
const SAMPLE_TODOS = [
  { id: 1, text: "Water the plants", done: false },
  { id: 2, text: "Read chapter 4", done: true },
  { id: 3, text: "Email the landlord", done: false },
];
'''),
  sec(1, "trim the text; if it is empty return the same list; otherwise a new list with { id: highest id + 1, text, done: false }", '''
// Adds a task. Returns a new array (the same array when the text is empty).
function addTodo(list, text) {
  const clean = text.trim();
  if (clean === "") return list;
  const id = list.reduce((max, t) => Math.max(max, t.id), 0) + 1;
  return [...list, { id, text: clean, done: false }];
}
''', ret="list"),
  sec(1, "map to a copy where the matching task has done flipped", '''
// Flips done for one task.
function toggleTodo(list, id) {
  return list.map((t) => (t.id === id ? { ...t, done: !t.done } : t));
}
''', ret="list"),
  sec(1, "filter out the task with this id", '''
// Removes one task.
function removeTodo(list, id) {
  return list.filter((t) => t.id !== id);
}
''', ret="list"),
  sec(1, "how many tasks are not done", '''
// Number of tasks still to do.
function remainingCount(list) {
  return list.filter((t) => !t.done).length;
}
''', ret="0"),
  sec(3, '"active" keeps tasks not done, "done" keeps done tasks, anything else keeps all', '''
// Tasks for a filter: "all", "active" or "done".
function filterTodos(list, filter) {
  if (filter === "active") return list.filter((t) => !t.done);
  if (filter === "done") return list.filter((t) => t.done);
  return list;
}
''', ret="list"),
 ],
 app=[
  sec(0, "", '''
const STORAGE_KEY = "jspa-todos";
const form = document.querySelector("#todo-form");
const input = document.querySelector("#todo-text");
const listEl = document.querySelector("#todo-list");
const countEl = document.querySelector("#count");
let filter = "all";
'''),
  sec(1, "clear the list, create one <li> per task (checkbox, text, delete button with data-id), and update the count text", '''
// Draws the list from state. Uses filterTodos so the current filter applies.
function render() {
  listEl.innerHTML = "";
  for (const todo of filterTodos(todos, filter)) {
    const li = document.createElement("li");
    li.dataset.id = todo.id;
    li.classList.toggle("done", todo.done);
    const label = document.createElement("label");
    const box = document.createElement("input");
    box.type = "checkbox";
    box.checked = todo.done;
    const span = document.createElement("span");
    span.textContent = todo.text;
    label.append(box, span);
    const del = document.createElement("button");
    del.type = "button";
    del.className = "secondary";
    del.textContent = "Delete";
    del.setAttribute("aria-label", "Delete " + todo.text);
    li.append(label, del);
    listEl.append(li);
  }
  const left = remainingCount(todos);
  countEl.textContent = left + (left === 1 ? " task left" : " tasks left");
}
'''),
  sec(2, "listen for submit (preventDefault, addTodo, clear the input, update) and for change/click on the list (one delegated listener each)", '''
// Connects the form and the list. update() saves and redraws.
function bindEvents() {
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    todos = addTodo(todos, input.value);
    input.value = "";
    update();
  });
  listEl.addEventListener("change", (event) => {
    if (!event.target.matches("input[type=checkbox]")) return;
    todos = toggleTodo(todos, Number(event.target.closest("li").dataset.id));
    update();
  });
  listEl.addEventListener("click", (event) => {
    const del = event.target.closest("button");
    if (!del) return;
    todos = removeTodo(todos, Number(del.closest("li").dataset.id));
    update();
  });
}
'''),
  sec(3, "one listener on each filter button: set filter, update every button's aria-pressed, render", '''
// Connects the filter buttons.
function bindFilters() {
  const buttons = document.querySelectorAll("[data-filter]");
  for (const b of buttons) {
    b.addEventListener("click", () => {
      filter = b.dataset.filter;
      for (const other of buttons) other.setAttribute("aria-pressed", String(other === b));
      render();
    });
  }
}
'''),
  sec(3, "localStorage.setItem(STORAGE_KEY, JSON.stringify(list))", '''
// Saves the tasks.
function saveTodos(list) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
}
'''),
  sec(3, "read STORAGE_KEY; parse it inside try/catch; return SAMPLE_TODOS when it is missing, broken or not an array", '''
// Loads the tasks, or the samples on a first visit or when the saved data is broken.
function loadTodos() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    return Array.isArray(saved) ? saved : SAMPLE_TODOS;
  } catch (e) {
    return SAMPLE_TODOS;
  }
}
''', ret="SAMPLE_TODOS"),
  sec(0, "", '''
function update() {
  saveTodos(todos);
  render();
}

let todos = loadTodos();
render();
bindEvents();
bindFilters();
'''),
 ],
 tests=[
  dict(stage=1, name="Adding a task", kind="value", expr="addTodo(SAMPLE_TODOS, '  Buy stamps ').at(-1)", expect={"id": 4, "text": "Buy stamps", "done": False}),
  dict(stage=1, name="Empty text adds nothing", kind="value", expr="addTodo(SAMPLE_TODOS, '   ') === SAMPLE_TODOS", expect=True),
  dict(stage=1, name="Toggle and remove return new lists", kind="value", expr="[toggleTodo(SAMPLE_TODOS, 1)[0].done, SAMPLE_TODOS[0].done, removeTodo(SAMPLE_TODOS, 2).map((t) => t.id)]", expect=[True, False, [1, 3]]),
  dict(stage=1, name="Remaining count", kind="value", expr="[remainingCount(SAMPLE_TODOS), remainingCount([])]", expect=[2, 0]),
  dict(stage=3, name="Filters", kind="value", expr="[filterTodos(SAMPLE_TODOS, 'active').map((t) => t.id), filterTodos(SAMPLE_TODOS, 'done').map((t) => t.id), filterTodos(SAMPLE_TODOS, 'all').length]", expect=[[1, 3], [2], 3]),
 ],
 ui=[
  dict(stage=1, name="The list is rendered from state", kind="check", code="return document.querySelectorAll('#todo-list li').length === 3 && document.querySelector('#count').textContent === '2 tasks left' && document.querySelector('#todo-list li:nth-child(2)').classList.contains('done')", expectText="3 items, '2 tasks left', item 2 done"),
  dict(stage=1, name="Task text is shown as text, not HTML", kind="check", code="todos = [{ id: 9, text: '<b>bold</b>', done: false }]; render(); const ok = document.querySelector('#todo-list span').textContent === '<b>bold</b>'; todos = loadTodos(); render(); return ok", expectText="textContent, not innerHTML"),
  dict(stage=2, name="Adding from the form", kind="check", code="document.querySelector('#todo-text').value = 'Buy stamps'; document.querySelector('#todo-form').requestSubmit(); return document.querySelectorAll('#todo-list li').length === 4 && document.querySelector('#count').textContent === '3 tasks left' && document.querySelector('#todo-text').value === ''", expectText="4 items, '3 tasks left', input cleared"),
  dict(stage=2, name="An empty task is ignored", kind="check", code="document.querySelector('#todo-text').value = '   '; document.querySelector('#todo-form').requestSubmit(); return document.querySelectorAll('#todo-list li').length === 4", expectText="still 4 items"),
  dict(stage=2, name="Ticking and deleting through the list", kind="check", code="const box = document.querySelector('#todo-list li:first-child input'); box.click(); const left = document.querySelector('#count').textContent; document.querySelector('[aria-label=\"Delete Read chapter 4\"]').click(); return left === '2 tasks left' && document.querySelectorAll('#todo-list li').length === 3", expectText="'2 tasks left', then 3 items"),
  dict(stage=3, name="Filter buttons", kind="check", code="document.querySelector('[data-filter=\"done\"]').click(); const n = document.querySelectorAll('#todo-list li').length; const pressed = document.querySelector('[data-filter=\"done\"]').getAttribute('aria-pressed'); document.querySelector('[data-filter=\"all\"]').click(); return n === 1 && pressed === 'true' && document.querySelector('[data-filter=\"done\"]').getAttribute('aria-pressed') === 'false'", expectText="Done shows 1 task; aria-pressed follows"),
  dict(stage=3, name="Changes are saved as JSON", kind="check", code="const saved = JSON.parse(localStorage.getItem('jspa-todos')); return Array.isArray(saved) && saved.length === 3 && saved.some((t) => t.text === 'Buy stamps')", expectText="localStorage jspa-todos holds 3 tasks"),
  dict(stage=3, name="Broken saved data falls back to the samples", kind="check", code="localStorage.setItem('jspa-todos', '{oops'); const a = loadTodos(); localStorage.removeItem('jspa-todos'); return a === SAMPLE_TODOS && loadTodos() === SAMPLE_TODOS", expectText="loadTodos() returns SAMPLE_TODOS"),
 ],
 stages=[
  dict(n=1, slug="state-and-render", title="State and rendering", lessons=["lesson-066", "lesson-067", "lesson-054"], goal="Write the state functions and draw the list from state.", concepts=["application state", "rendering from state", "createElement", "textContent"],
       steps=["Discover the problem: the list on screen must always match the data.", "Implement addTodo, toggleTodo, removeTodo and remainingCount in todos.js.", "Implement render() in app.js: one <li> per task, built with createElement and textContent.", "Run the tests. One checks that task text is never treated as HTML."]),
  dict(n=2, slug="events", title="Events", lessons=["lesson-056", "lesson-059", "lesson-062"], goal="Add, tick and delete tasks with a form and delegated listeners.", concepts=["submit events", "preventDefault", "event delegation", "closest and data attributes"],
       steps=["Implement bindEvents: the form's submit, and one change and one click listener on the list.", "Find the task with event.target.closest('li').dataset.id.", "Press Run App and use the list.", "Run the tests."]),
  dict(n=3, slug="filters-and-storage", title="Filters and storage", lessons=["lesson-068", "lesson-069", "lesson-055"], goal="Filter the list and keep it between visits.", concepts=["aria-pressed", "localStorage", "JSON", "try/catch fallbacks", "acceptance tests"],
       steps=["Implement filterTodos and bindFilters.", "Implement saveTodos and loadTodos with a safe fallback.", "Run all the tests.", "Download the project and open index.html: your list now survives a real reload."]),
 ],
 troubleshooting=[("Clicking a new task's checkbox does nothing.", "Listeners added to each <li> are lost when render() rebuilds the list. Listen once on the <ul> and use event.target."), ("The page reloads when I press Add.", "Call event.preventDefault() in the submit listener."), ("A task with < in it breaks the page.", "Set textContent, not innerHTML.")],
 extensions=["Double-click a task to edit its text.", "Add a Clear completed button.", "Show the number of tasks per filter on the buttons."],
 prompts=prompts("Interactive To-Do List", "explain why event delegation keeps working after render() rebuilds the list.", "check my render() and listeners for duplicated listeners or HTML injection.", "edit a task's text in place."),
 sampleData={"todos.json": [{"id": 1, "text": "Water the plants", "done": False}]},
 demo="document.querySelector('#todo-text').value = 'Buy stamps'; document.querySelector('#todo-form').requestSubmit();",
)

# ---------------------------------------------------------------- Project 22
P22 = dict(
 number=22, level=3, appTitle="Personal Notes Application", logicFile="notes.js",
 logicIntro="note state. Pure functions over an array of notes; the clock is passed in so tests are repeatable.",
 appIntro="renders the note list and the editor and handles events. You write this file.",
 summary="A two-pane notes app: a searchable list sorted by last edit and an editor that saves as you type, with word counts and localStorage.",
 problem="Quick notes end up scattered across sticky notes and chat messages. A simple notes app needs a list sorted by most recently edited, an editor that saves while typing, search across titles and text, and storage so notes survive a reload.",
 scope=SCOPE,
 requirements=["Create, update and delete notes immutably; each note has id, title, body and updated time.", "Sort the list by last update, newest first.", "Search titles and bodies, ignoring capitals.", "Select a note to edit it; typing updates the note and the list.", "Show the word count of the selected note.", "Save to localStorage and load on start, with sample notes as the fallback."],
 userStories=["As a writer, I want my latest note at the top.", "As a writer, I want to find a note by any word in it.", "As a writer, I want notes saved without pressing Save."],
 acceptance=["The list starts with 3 notes, newest first.", "Typing in the editor moves that note to the top.", "Searching 'milk' shows only 'Shopping'.", "New note creates an empty 'Untitled' note and selects it."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Search box, note list, editor and buttons."}, {"name": "State", "file": "notes.js", "role": "Create, update, delete, sort, search, word count. Your work."}, {"name": "View and events", "file": "app.js", "role": "renderList, renderEditor, events, storage. Your work."}],
 flow="Input/click → notes = createNote / updateNote / deleteNote(…, now) → save → renderList() + renderEditor()",
 html='''
<main class="app notes">
  <h1>Notes</h1>
  <div class="row"><div class="field" style="flex:1"><label for="search">Search notes</label><input id="search" type="search"></div><button type="button" id="new-note">New note</button></div>
  <div class="panes">
    <ul id="note-list" class="list" aria-label="Notes"></ul>
    <section id="editor" aria-label="Editor">
      <div class="field"><label for="title">Title</label><input id="title"></div>
      <div class="field"><label for="body">Note</label><textarea id="body" rows="8"></textarea></div>
      <div class="row"><p id="words" class="small muted" aria-live="polite"></p><button type="button" id="delete" class="secondary">Delete note</button></div>
    </section>
  </div>
</main>
''',
 css=".panes { display: grid; grid-template-columns: 1fr 1.6fr; gap: 12px; }\n@media (max-width: 560px) { .panes { grid-template-columns: 1fr; } }\n#note-list button { all: unset; cursor: pointer; display: block; width: 100%; }\n#note-list li.selected { border-color: #2f5bd3; background: #eef2fd; }\n#note-list button:focus-visible { outline: 3px solid #2f5bd3; }\ntextarea { width: 100%; box-sizing: border-box; }",
 logic=[
  sec(0, "", '''
// Sample notes (fictional). updated is a timestamp in milliseconds.
const SAMPLE_NOTES = [
  { id: 1, title: "Shopping", body: "Milk, eggs and coffee", updated: 3000 },
  { id: 2, title: "Ideas", body: "A plant-watering reminder app", updated: 1000 },
  { id: 3, title: "Meeting", body: "Ask about the project timeline", updated: 2000 },
];
'''),
  sec(1, "sort a copy by updated, newest first", '''
// Notes, newest first (a copy).
function sortNotes(notes) {
  return [...notes].sort((a, b) => b.updated - a.updated);
}
''', ret="notes"),
  sec(1, "count words: trim, split on whitespace, 0 for empty text", '''
// Number of words in a text.
function wordCount(text) {
  const clean = text.trim();
  return clean === "" ? 0 : clean.split(/\\s+/).length;
}
''', ret="0"),
  sec(2, "return { notes: new array with the note added, note } where note = { id: highest + 1, title: \"Untitled\", body: \"\", updated: now }", '''
// Creates an empty note. Returns { notes, note }.
function createNote(notes, now) {
  const note = { id: notes.reduce((m, n) => Math.max(m, n.id), 0) + 1, title: "Untitled", body: "", updated: now };
  return { notes: [...notes, note], note };
}
''', ret="{ notes, note: null }"),
  sec(2, "map to a copy where the note with this id gets the changes and updated = now", '''
// Applies changes ({ title } and/or { body }) to one note.
function updateNote(notes, id, changes, now) {
  return notes.map((n) => (n.id === id ? { ...n, ...changes, updated: now } : n));
}
''', ret="notes"),
  sec(2, "filter out the note", '''
// Removes a note.
function deleteNote(notes, id) {
  return notes.filter((n) => n.id !== id);
}
''', ret="notes"),
  sec(3, "keep notes whose title or body includes the query, ignoring capitals", '''
// Notes matching a search.
function searchNotes(notes, query) {
  const q = query.trim().toLowerCase();
  if (q === "") return notes;
  return notes.filter((n) => (n.title + " " + n.body).toLowerCase().includes(q));
}
''', ret="notes"),
 ],
 app=[
  sec(0, "", '''
const STORAGE_KEY = "jspa-notes";
const $ = (id) => document.querySelector("#" + id);
const now = () => Date.now();
let selectedId = null;
'''),
  sec(1, "clear #note-list; one <li> per note (search, then sortNotes) with a <button data-id> holding the title and a short preview; mark the selected one", '''
// Draws the note list.
function renderList() {
  const list = $("note-list");
  list.innerHTML = "";
  for (const note of sortNotes(searchNotes(notes, $("search").value))) {
    const li = document.createElement("li");
    li.classList.toggle("selected", note.id === selectedId);
    const b = document.createElement("button");
    b.type = "button";
    b.dataset.id = note.id;
    b.setAttribute("aria-current", String(note.id === selectedId));
    const strong = document.createElement("strong");
    strong.textContent = note.title || "Untitled";
    const preview = document.createElement("div");
    preview.className = "small muted";
    preview.textContent = note.body.slice(0, 40);
    b.append(strong, preview);
    li.append(b);
    list.append(li);
  }
  if (!list.children.length) list.innerHTML = "<li>No notes match.</li>";
}
'''),
  sec(1, "fill #title and #body from the selected note (or empty and disabled when none) and show the word count", '''
// Shows the selected note in the editor.
function renderEditor() {
  const note = notes.find((n) => n.id === selectedId);
  for (const id of ["title", "body", "delete"]) $(id).disabled = !note;
  $("title").value = note ? note.title : "";
  $("body").value = note ? note.body : "";
  $("words").textContent = note ? wordCount(note.body) + " words" : "Select or create a note.";
}
'''),
  sec(2, "click on the list selects a note; New note creates and selects one and focuses the title; typing in title/body updates the note; Delete removes it", '''
// Connects the list, the editor and the buttons.
function bindEvents() {
  $("note-list").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-id]");
    if (!b) return;
    selectedId = Number(b.dataset.id);
    renderList();
    renderEditor();
  });
  $("new-note").addEventListener("click", () => {
    const r = createNote(notes, now());
    notes = r.notes;
    selectedId = r.note.id;
    update();
    $("title").focus();
  });
  for (const field of ["title", "body"]) {
    $(field).addEventListener("input", () => {
      notes = updateNote(notes, selectedId, { [field]: $(field).value }, now());
      saveNotes(notes);
      renderList();
      $("words").textContent = wordCount($("body").value) + " words";
    });
  }
  $("delete").addEventListener("click", () => {
    notes = deleteNote(notes, selectedId);
    selectedId = null;
    update();
  });
}
'''),
  sec(3, "re-render the list on every input in the search box", '''
// Connects the search box.
function bindSearch() {
  $("search").addEventListener("input", renderList);
}
'''),
  sec(3, "setItem with JSON.stringify", '''
// Saves the notes.
function saveNotes(list) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
}
'''),
  sec(3, "parse inside try/catch; fall back to SAMPLE_NOTES", '''
// Loads the notes or the samples.
function loadNotes() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    return Array.isArray(saved) ? saved : SAMPLE_NOTES;
  } catch (e) {
    return SAMPLE_NOTES;
  }
}
''', ret="SAMPLE_NOTES"),
  sec(0, "", '''
function update() {
  saveNotes(notes);
  renderList();
  renderEditor();
}

let notes = loadNotes();
selectedId = sortNotes(notes)[0]?.id ?? null;
renderList();
renderEditor();
bindEvents();
bindSearch();
'''),
 ],
 tests=[
  dict(stage=1, name="Newest first, without changing the original", kind="value", expr="[sortNotes(SAMPLE_NOTES).map((n) => n.id), SAMPLE_NOTES[0].id]", expect=[[1, 3, 2], 1]),
  dict(stage=1, name="Word counts", kind="value", expr="[wordCount('Milk, eggs and coffee'), wordCount('  one   two '), wordCount('   ')]", expect=[4, 2, 0]),
  dict(stage=2, name="Creating a note", kind="value", expr="(() => { const r = createNote(SAMPLE_NOTES, 5000); return [r.notes.length, r.note]; })()", expect=[4, {"id": 4, "title": "Untitled", "body": "", "updated": 5000}]),
  dict(stage=2, name="Updating a note", kind="value", expr="updateNote(SAMPLE_NOTES, 2, { body: 'Changed' }, 9000)[1]", expect={"id": 2, "title": "Ideas", "body": "Changed", "updated": 9000}),
  dict(stage=2, name="Deleting a note", kind="value", expr="deleteNote(SAMPLE_NOTES, 1).map((n) => n.id)", expect=[2, 3]),
  dict(stage=3, name="Search titles and bodies", kind="value", expr="[searchNotes(SAMPLE_NOTES, 'MILK').map((n) => n.title), searchNotes(SAMPLE_NOTES, 'meet').map((n) => n.id), searchNotes(SAMPLE_NOTES, '').length]", expect=[["Shopping"], [3], 3]),
 ],
 ui=[
  dict(stage=1, name="The list is sorted, newest first", kind="check", code="return [...document.querySelectorAll('#note-list strong')].map((s) => s.textContent).join() === 'Shopping,Meeting,Ideas'", expectText="Shopping, Meeting, Ideas"),
  dict(stage=1, name="The newest note is in the editor", kind="check", code="return document.querySelector('#title').value === 'Shopping' && document.querySelector('#words').textContent === '4 words'", expectText="Shopping, 4 words"),
  dict(stage=2, name="Selecting a note", kind="check", code="document.querySelector('#note-list button[data-id=\"2\"]').click(); return document.querySelector('#title').value === 'Ideas' && document.querySelector('#note-list button[data-id=\"2\"]').getAttribute('aria-current') === 'true'", expectText="Ideas in the editor, aria-current"),
  dict(stage=2, name="Typing moves the note to the top", kind="check", code="const b = document.querySelector('#body'); b.value = 'A plant-watering reminder app with alerts'; b.dispatchEvent(new Event('input')); return document.querySelector('#note-list strong').textContent === 'Ideas' && document.querySelector('#words').textContent === '6 words'", expectText="Ideas first, 6 words"),
  dict(stage=2, name="New note is created, selected and focused", kind="check", code="document.querySelector('#new-note').click(); return document.querySelectorAll('#note-list li').length === 4 && document.querySelector('#title').value === 'Untitled' && document.activeElement === document.querySelector('#title')", expectText="4 notes, Untitled selected, title focused"),
  dict(stage=2, name="Deleting the selected note", kind="check", code="document.querySelector('#delete').click(); return document.querySelectorAll('#note-list li').length === 3 && document.querySelector('#title').disabled", expectText="3 notes, editor disabled"),
  dict(stage=3, name="Search filters the list", kind="check", code="const s = document.querySelector('#search'); s.value = 'milk'; s.dispatchEvent(new Event('input')); const r = [...document.querySelectorAll('#note-list strong')].map((x) => x.textContent).join(); s.value = ''; s.dispatchEvent(new Event('input')); return r === 'Shopping'", expectText="only Shopping"),
  dict(stage=3, name="Notes are saved", kind="check", code="const saved = JSON.parse(localStorage.getItem('jspa-notes') || 'null'); return Array.isArray(saved) && saved.length === 3 && saved.some((n) => n.body.endsWith('with alerts'))", expectText="3 notes saved, including the edit"),
 ],
 stages=[
  dict(n=1, slug="render", title="Render the notes", lessons=["lesson-067", "lesson-053", "lesson-054"], goal="Show the sorted list and the selected note.", concepts=["rendering from state", "createElement", "form values"],
       steps=["Discover the problem: notes everywhere.", "Implement sortNotes and wordCount.", "Implement renderList and renderEditor.", "Run the tests."]),
  dict(n=2, slug="edit", title="Select, create, edit, delete", lessons=["lesson-059", "lesson-062", "lesson-066"], goal="Make the list and editor interactive.", concepts=["delegation", "input events", "computed property names", "focus management"],
       steps=["Implement createNote, updateNote and deleteNote.", "Implement bindEvents: select, new, type, delete.", "Move focus to the title after New note.", "Press Run App and write a note."]),
  dict(n=3, slug="search-and-save", title="Search and save", lessons=["lesson-074", "lesson-068", "lesson-069"], goal="Search notes and keep them between visits.", concepts=["search", "localStorage", "JSON", "acceptance tests"],
       steps=["Implement searchNotes and bindSearch.", "Implement saveNotes and loadNotes.", "Run all the tests.", "Try an extension challenge."]),
 ],
 troubleshooting=[("Typing loses focus after every key.", "Only re-render the list while typing; do not rebuild the editor."), ("The newest note is not on top.", "Pass now() to updateNote so updated changes, and sort by updated."), ("Deleting leaves the old text in the editor.", "Set selectedId to null and call renderEditor().")],
 extensions=["Pin notes so they stay at the top.", "Show 'Saved' with the time of the last change.", "Export all notes as a .txt download."],
 prompts=prompts("Personal Notes Application", "explain why I pass the time into updateNote instead of calling Date.now() inside it.", "check my editor for focus problems and lost edits.", "pin notes to the top."),
 sampleData={"notes.json": [{"id": 1, "title": "Shopping", "body": "Milk, eggs and coffee"}]},
 demo="document.querySelector('#note-list button[data-id=\"3\"]').click();",
)

# ---------------------------------------------------------------- Project 23
P23 = dict(
 number=23, level=3, appTitle="Expense Tracking Dashboard", logicFile="tracker.js",
 logicIntro="expense state. Pure functions for validation and totals.",
 appIntro="renders the table and the dashboard and handles the form. You write this file.",
 summary="Log expenses with an accessible validated form, then see a dashboard of totals, category bars and budget warnings that updates from state.",
 problem="A user wants to log daily spending and see at a glance where the money goes and which category is over budget. The form must explain every mistake next to the field, and the dashboard must always agree with the table.",
 scope=SCOPE,
 requirements=["Validate a new expense: description required, amount above 0, a known category and a date.", "Show each error next to its field with aria-invalid and move focus to the first invalid field.", "Render the expense table from state, newest date first, with a delete button.", "Show the total and a bar per category, as a percentage of the largest category.", "Warn when a category is over its budget.", "Save to localStorage and load on start."],
 userStories=["As a user, I want to log a coffee in seconds.", "As a user, I want to see that I spent most on groceries.", "As a user, I want a warning when I go over a budget."],
 acceptance=["The dashboard starts at $187.50 with Groceries the largest bar.", "Submitting an empty form shows three errors and focuses Description.", "Adding $50 of Fun pushes Fun over its $40 budget and shows a warning."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Form, table and dashboard."}, {"name": "State", "file": "tracker.js", "role": "Validation, totals, bars, budget checks. Your work."}, {"name": "View and events", "file": "app.js", "role": "Rendering, form feedback, delete, storage. Your work."}],
 flow="Submit → validateExpense → errors? show + focus : expenses = [...expenses, e] → save → renderTable() + renderDashboard()",
 html='''
<main class="app">
  <h1>Expense Tracking Dashboard</h1>
  <form id="expense-form" novalidate>
    <div class="row">
      <div class="field"><label for="description">Description</label><input id="description" aria-describedby="description-error"><p id="description-error" class="error"></p></div>
      <div class="field"><label for="amount">Amount</label><input id="amount" inputmode="decimal" style="width:90px" aria-describedby="amount-error"><p id="amount-error" class="error"></p></div>
      <div class="field"><label for="category">Category</label><select id="category" aria-describedby="category-error"><option value="">Choose…</option><option>Groceries</option><option>Transport</option><option>Fun</option><option>Bills</option></select><p id="category-error" class="error"></p></div>
      <div class="field"><label for="date">Date</label><input id="date" type="date" value="2026-11-30"></div>
    </div>
    <button type="submit">Add expense</button>
    <p id="form-status" role="status"></p>
  </form>
  <section aria-labelledby="dash-h"><h2 id="dash-h">Dashboard</h2>
    <p class="big" id="total">–</p>
    <ul id="bars" class="bars"></ul>
    <ul id="warnings" class="list"></ul>
  </section>
  <h2>Expenses</h2>
  <table><thead><tr><th>Date</th><th>Description</th><th>Category</th><th class="num">Amount</th><th><span class="sr-only">Delete</span></th></tr></thead><tbody id="rows"></tbody></table>
</main>
''',
 css=".big { font-size: 1.6rem; font-weight: 700; }\n.bars { list-style: none; padding: 0; display: grid; gap: 4px; }\n.bars li { display: grid; grid-template-columns: 90px 1fr 80px; gap: 8px; align-items: center; }\n.bar { height: 14px; background: #2f5bd3; border-radius: 4px; }\n.bars .over .bar { background: #b3261e; }\n.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }",
 logic=[
  sec(0, "", '''
// Monthly budgets and sample expenses (fictional).
const BUDGETS = { Groceries: 200, Transport: 100, Fun: 40, Bills: 150 };
const SAMPLE_EXPENSES = [
  { id: 1, date: "2026-11-02", description: "Market", amount: 64.5, category: "Groceries" },
  { id: 2, date: "2026-11-05", description: "Bus pass", amount: 45, category: "Transport" },
  { id: 3, date: "2026-11-12", description: "Supermarket", amount: 48, category: "Groceries" },
  { id: 4, date: "2026-11-20", description: "Internet", amount: 30, category: "Bills" },
];
'''),
  sec(1, "sum of amounts rounded to cents", '''
// Total of the expenses.
function totalOf(expenses) {
  return Math.round(expenses.reduce((s, e) => s + e.amount, 0) * 100) / 100;
}
''', ret="0"),
  sec(1, "for each category in BUDGETS: { category, total, percent of the largest total (whole number), budget, over }", '''
// One bar per budget category.
function categoryBars(expenses, budgets) {
  const totals = Object.keys(budgets).map((category) => ({ category, total: totalOf(expenses.filter((e) => e.category === category)) }));
  const max = Math.max(1, ...totals.map((t) => t.total));
  return totals.map((t) => ({ ...t, percent: Math.round(t.total / max * 100), budget: budgets[t.category], over: t.total > budgets[t.category] }));
}
''', ret="[]"),
  sec(2, "errors object: description required; amount a number above 0; category one of the budget names; date in YYYY-MM-DD form", '''
// Problems with form input. An empty object means it is valid.
function validateExpense({ description, amount, category, date }, budgets) {
  const errors = {};
  if (description.trim() === "") errors.description = "Enter a description.";
  if (!(Number(amount) > 0)) errors.amount = "Enter an amount above 0.";
  if (!(category in budgets)) errors.category = "Choose a category.";
  if (!/^\\d{4}-\\d{2}-\\d{2}$/.test(date)) errors.date = "Choose a date.";
  return errors;
}
''', ret="{}"),
  sec(3, "messages for categories over budget: \"Fun is $10.00 over its $40 budget.\"", '''
// Warnings for categories over budget.
function budgetWarnings(bars) {
  return bars.filter((b) => b.over).map((b) => b.category + " is $" + (b.total - b.budget).toFixed(2) + " over its $" + b.budget + " budget.");
}
''', ret="[]"),
 ],
 app=[
  sec(0, "", '''
const STORAGE_KEY = "jspa-expenses";
const $ = (id) => document.querySelector("#" + id);
const money = (n) => "$" + n.toFixed(2);
'''),
  sec(1, "rows newest date first (sort a copy); each row has the four values (amount formatted) and a Delete button with data-id", '''
// Draws the expense table.
function renderTable() {
  $("rows").innerHTML = "";
  for (const e of [...expenses].sort((a, b) => b.date.localeCompare(a.date))) {
    const tr = document.createElement("tr");
    for (const v of [e.date, e.description, e.category, money(e.amount)]) {
      const td = document.createElement("td");
      td.textContent = v;
      tr.append(td);
    }
    tr.lastChild.className = "num";
    const td = document.createElement("td");
    const b = document.createElement("button");
    b.type = "button"; b.className = "secondary"; b.textContent = "Delete";
    b.dataset.id = e.id;
    b.setAttribute("aria-label", "Delete " + e.description);
    td.append(b);
    tr.append(td);
    $("rows").append(tr);
  }
}
'''),
  sec(1, "show the total; one <li> per category bar (name, a div.bar with width = percent%, amount); add class over when over budget; list the warnings", '''
// Draws the dashboard.
function renderDashboard() {
  $("total").textContent = money(totalOf(expenses)) + " spent";
  const bars = categoryBars(expenses, BUDGETS);
  $("bars").innerHTML = "";
  for (const b of bars) {
    const li = document.createElement("li");
    li.classList.toggle("over", b.over);
    const name = document.createElement("span"); name.textContent = b.category;
    const bar = document.createElement("div"); bar.className = "bar"; bar.style.width = b.percent + "%";
    const amount = document.createElement("span"); amount.textContent = money(b.total); amount.className = "num";
    li.append(name, bar, amount);
    $("bars").append(li);
  }
  $("warnings").innerHTML = "";
  for (const w of budgetWarnings(bars)) { const li = document.createElement("li"); li.textContent = w; $("warnings").append(li); }
}
'''),
  sec(2, "submit: read the fields, validate; show or clear each error and aria-invalid; focus the first invalid field; otherwise add the expense, reset, announce and update", '''
// Connects the form.
function bindForm() {
  $("expense-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const input = { description: $("description").value, amount: $("amount").value, category: $("category").value, date: $("date").value };
    const errors = validateExpense(input, BUDGETS);
    let first = null;
    for (const name of ["description", "amount", "category"]) {
      $(name + "-error").textContent = errors[name] || "";
      $(name).setAttribute("aria-invalid", String(!!errors[name]));
      if (errors[name] && !first) first = $(name);
    }
    if (first) { first.focus(); $("form-status").textContent = Object.keys(errors).length + " problem(s) to fix."; return; }
    const id = expenses.reduce((m, e) => Math.max(m, e.id), 0) + 1;
    expenses = [...expenses, { id, date: input.date, description: input.description.trim(), amount: Math.round(Number(input.amount) * 100) / 100, category: input.category }];
    $("description").value = ""; $("amount").value = ""; $("category").value = "";
    $("form-status").textContent = "Expense added.";
    update();
  });
}
'''),
  sec(3, "one click listener on the table body removes the expense with the button's data-id", '''
// Connects the delete buttons (delegation).
function bindTable() {
  $("rows").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-id]");
    if (!b) return;
    expenses = expenses.filter((e) => e.id !== Number(b.dataset.id));
    update();
  });
}
'''),
  sec(3, "save with JSON.stringify", '''
// Saves the expenses.
function saveExpenses(list) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
}
'''),
  sec(3, "parse safely, fall back to SAMPLE_EXPENSES", '''
// Loads the expenses or the samples.
function loadExpenses() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    return Array.isArray(saved) ? saved : SAMPLE_EXPENSES;
  } catch (e) {
    return SAMPLE_EXPENSES;
  }
}
''', ret="SAMPLE_EXPENSES"),
  sec(0, "", '''
function update() {
  saveExpenses(expenses);
  renderTable();
  renderDashboard();
}

let expenses = loadExpenses();
renderTable();
renderDashboard();
bindForm();
bindTable();
'''),
 ],
 tests=[
  dict(stage=1, name="Total", kind="value", expr="[totalOf(SAMPLE_EXPENSES), totalOf([])]", expect=[187.5, 0]),
  dict(stage=1, name="Category bars", kind="value", expr="categoryBars(SAMPLE_EXPENSES, BUDGETS).map((b) => [b.category, b.total, b.percent, b.over])", expect=[["Groceries", 112.5, 100, False], ["Transport", 45, 40, False], ["Fun", 0, 0, False], ["Bills", 30, 27, False]]),
  dict(stage=2, name="A valid expense", kind="value", expr="validateExpense({ description: 'Coffee', amount: '3.5', category: 'Fun', date: '2026-11-30' }, BUDGETS)", expect={}),
  dict(stage=2, name="Every problem is reported", kind="value", expr="validateExpense({ description: ' ', amount: '0', category: 'Pets', date: '' }, BUDGETS)", expect={"description": "Enter a description.", "amount": "Enter an amount above 0.", "category": "Choose a category.", "date": "Choose a date."}),
  dict(stage=3, name="Budget warnings", kind="value", expr="budgetWarnings(categoryBars([...SAMPLE_EXPENSES, { id: 9, date: '2026-11-30', description: 'Concert', amount: 50, category: 'Fun' }], BUDGETS))", expect=["Fun is $10.00 over its $40 budget."]),
 ],
 ui=[
  dict(stage=1, name="The table and dashboard render from state", kind="check", code="return document.querySelectorAll('#rows tr').length === 4 && document.querySelector('#rows td').textContent === '2026-11-20' && document.querySelector('#total').textContent === '$187.50 spent' && document.querySelector('#bars li .bar').style.width === '100%'", expectText="4 rows newest first, $187.50, Groceries bar 100%"),
  dict(stage=2, name="An empty form shows errors and focuses the first field", kind="check", code="document.querySelector('#expense-form').requestSubmit(); return document.querySelector('#description-error').textContent === 'Enter a description.' && document.querySelector('#amount').getAttribute('aria-invalid') === 'true' && document.activeElement === document.querySelector('#description')", expectText="errors shown, Description focused"),
  dict(stage=2, name="A valid expense is added and the errors clear", kind="check", code="const v = (id, x) => { document.querySelector('#' + id).value = x; }; v('description', 'Concert'); v('amount', '50'); v('category', 'Fun'); document.querySelector('#expense-form').requestSubmit(); return document.querySelectorAll('#rows tr').length === 5 && document.querySelector('#description-error').textContent === '' && document.querySelector('#total').textContent === '$237.50 spent' && document.querySelector('#form-status').textContent === 'Expense added.'", expectText="5 rows, $237.50, errors cleared"),
  dict(stage=3, name="Going over budget shows a warning", kind="check", code="return document.querySelector('#warnings').textContent === 'Fun is $10.00 over its $40 budget.' && document.querySelector('#bars li:nth-child(3)').classList.contains('over')", expectText="Fun warning and red bar"),
  dict(stage=3, name="Deleting removes the expense and the warning", kind="check", code="document.querySelector('[aria-label=\"Delete Concert\"]').click(); return document.querySelectorAll('#rows tr').length === 4 && document.querySelector('#warnings').children.length === 0 && JSON.parse(localStorage.getItem('jspa-expenses')).length === 4", expectText="4 rows, no warnings, 4 saved"),
 ],
 stages=[
  dict(n=1, slug="dashboard", title="Table and dashboard", lessons=["lesson-067", "lesson-055", "lesson-054"], goal="Render the table and the dashboard from state.", concepts=["rendering from state", "inline styles from data", "classList.toggle"],
       steps=["Discover the problem: where does the money go?", "Implement totalOf and categoryBars in tracker.js.", "Implement renderTable and renderDashboard in app.js.", "Run the tests."]),
  dict(n=2, slug="form", title="Accessible form", lessons=["lesson-061", "lesson-064", "lesson-065"], goal="Validate input and explain every error next to its field.", concepts=["form values", "custom validation", "aria-invalid", "focus management"],
       steps=["Implement validateExpense.", "Implement bindForm: errors next to fields, aria-invalid, focus on the first problem, a status message.", "Press Run App and submit an empty form with the keyboard.", "Run the tests."]),
  dict(n=3, slug="budgets-and-storage", title="Budgets, delete and storage", lessons=["lesson-059", "lesson-068", "lesson-071"], goal="Warn about budgets, delete expenses and keep them.", concepts=["delegation", "localStorage", "separating data, logic and presentation", "acceptance tests"],
       steps=["Implement budgetWarnings.", "Implement bindTable with one delegated listener.", "Implement saveExpenses and loadExpenses.", "Run all the tests, then try an extension."]),
 ],
 troubleshooting=[("Errors stay after fixing a field.", "Clear every field's message and aria-invalid on each submit, not only the invalid ones."), ("The amount is stored as text.", "Convert with Number before storing; the form only gives strings."), ("The largest bar is not 100%.", "Divide by the largest total, not by the overall total.")],
 extensions=["Filter the table by month.", "Edit the budgets in the page.", "Export the expenses as CSV."],
 prompts=prompts("Expense Tracking Dashboard", "explain how to move focus to the first invalid field and why it matters.", "check my form for accessibility problems.", "filter by month."),
 sampleData={"budgets.json": {"Groceries": 200, "Transport": 100, "Fun": 40, "Bills": 150}},
 demo="",
)

# ---------------------------------------------------------------- Project 24
P24 = dict(
 number=24, level=3, appTitle="Interactive Form Builder", logicFile="builder.js",
 logicIntro="form configuration state. Pure functions over an array of field definitions.",
 appIntro="renders the field list and a live preview built with DOM methods. You write this file.",
 summary="Design a form from field definitions: add, reorder and remove fields, see a live accessible preview built with DOM methods, and export the definition as JSON.",
 problem="Event organisers keep asking for slightly different sign-up forms. A form builder lets them describe fields as data (type, label, required) and see the real form straight away. The preview must be accessible and must validate required fields, and the definition must be exportable as JSON.",
 scope=SCOPE,
 requirements=["Add a field with a type (text, email, number, checkbox), a label and a required flag; reject empty or duplicate labels.", "Move a field up or down and remove it.", "Render the field list with Up, Down and Remove buttons (disabled at the ends).", "Build the preview with createElement: every input has a <label for> and required fields are marked.", "On preview submit, report missing required fields.", "Export the definition as formatted JSON and import it back, rejecting invalid JSON."],
 userStories=["As an organiser, I want to add 'Dietary needs' and see it in the form.", "As an organiser, I want to put Email first.", "As an organiser, I want to save the design and load it later."],
 acceptance=["The builder starts with Name and Email; the preview has two labelled inputs.", "Adding 'Age' (number) adds a third field.", "Moving Email up makes it first in the preview.", "Submitting the empty preview reports 'Missing: Name, Email'."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Field form, field list, preview and JSON box."}, {"name": "State", "file": "builder.js", "role": "Add, move, remove, slug ids, import validation. Your work."}, {"name": "View and events", "file": "app.js", "role": "Field list, preview, events, export and import. Your work."}],
 flow="Builder events → fields = addField / moveField / removeField(fields, …) → renderFields() + renderPreview(); preview submit → missing required; Export → JSON.stringify; Import → parseDefinition",
 html='''
<main class="app">
  <h1>Interactive Form Builder</h1>
  <form id="field-form" class="row" novalidate>
    <div class="field"><label for="f-label">Label</label><input id="f-label"></div>
    <div class="field"><label for="f-type">Type</label><select id="f-type"><option>text</option><option>email</option><option>number</option><option>checkbox</option></select></div>
    <label><input id="f-required" type="checkbox"> Required</label>
    <button type="submit">Add field</button>
  </form>
  <p id="builder-error" class="error" aria-live="polite"></p>
  <ol id="fields" class="list"></ol>
  <h2>Preview</h2>
  <form id="preview" class="preview" novalidate></form>
  <p id="preview-status" role="status"></p>
  <h2>Definition (JSON)</h2>
  <textarea id="json" rows="6" aria-label="Form definition as JSON"></textarea>
  <div class="row"><button type="button" id="export" class="secondary">Export</button><button type="button" id="import" class="secondary">Import</button></div>
  <p id="json-status" role="status"></p>
</main>
''',
 css=".preview { border: 1px dashed #b9c1cf; border-radius: 10px; padding: 10px; }\n.req { color: #b3261e; }\ntextarea { width: 100%; box-sizing: border-box; font-family: ui-monospace, monospace; }",
 logic=[
  sec(0, "", '''
const FIELD_TYPES = ["text", "email", "number", "checkbox"];
const SAMPLE_FIELDS = [
  { id: "name", label: "Name", type: "text", required: true },
  { id: "email", label: "Email", type: "email", required: true },
];
'''),
  sec(1, "lower-case, replace every run of characters that are not a–z or 0–9 with -, trim - from the ends", '''
// An id made from a label: "Dietary needs!" → "dietary-needs".
function slugify(label) {
  return label.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
}
''', ret='""'),
  sec(2, "trim the label; error if empty, if the type is unknown or if the slug is already used; otherwise a new array with { id, label, type, required }", '''
// Adds a field. Returns { ok: true, fields } or { ok: false, error }.
function addField(fields, label, type, required) {
  const clean = label.trim();
  if (clean === "") return { ok: false, error: "Enter a label." };
  if (!FIELD_TYPES.includes(type)) return { ok: false, error: "Choose a field type." };
  const id = slugify(clean);
  if (id === "" || fields.some((f) => f.id === id)) return { ok: false, error: "There is already a field called " + clean + "." };
  return { ok: true, fields: [...fields, { id, label: clean, type, required: !!required }] };
}
''', ret='{ ok: false, error: "Not written yet." }'),
  sec(2, "swap the field at index with its neighbour (direction -1 or +1) in a copy; return the same array when it would leave the ends", '''
// Moves the field at index up (-1) or down (+1).
function moveField(fields, index, direction) {
  const target = index + direction;
  if (target < 0 || target >= fields.length) return fields;
  const copy = [...fields];
  [copy[index], copy[target]] = [copy[target], copy[index]];
  return copy;
}
''', ret="fields"),
  sec(2, "filter out the field with this id", '''
// Removes a field.
function removeField(fields, id) {
  return fields.filter((f) => f.id !== id);
}
''', ret="fields"),
  sec(3, "JSON.parse in try/catch; must be an array of objects with string id and label, a known type and a boolean required", '''
// Reads a definition from JSON text. Returns { ok: true, fields } or { ok: false, error }.
function parseDefinition(text) {
  let data;
  try { data = JSON.parse(text); } catch (e) { return { ok: false, error: "That is not valid JSON." }; }
  const valid = Array.isArray(data) && data.every((f) => f && typeof f.id === "string" && typeof f.label === "string" && FIELD_TYPES.includes(f.type) && typeof f.required === "boolean");
  return valid ? { ok: true, fields: data } : { ok: false, error: "The JSON is not a list of fields." };
}
''', ret='{ ok: false, error: "Not written yet." }'),
 ],
 app=[
  sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);
let fields = SAMPLE_FIELDS;
'''),
  sec(1, "one <li> per field: its label and type, and Up, Down and Remove buttons with data-action and data-index (Up disabled on the first, Down on the last)", '''
// Draws the builder's field list.
function renderFields() {
  $("fields").innerHTML = "";
  fields.forEach((f, i) => {
    const li = document.createElement("li");
    const text = document.createElement("span");
    text.textContent = f.label + " · " + f.type + (f.required ? " · required" : "");
    const actions = document.createElement("span");
    for (const [action, label, disabled] of [["up", "Up", i === 0], ["down", "Down", i === fields.length - 1], ["remove", "Remove", false]]) {
      const b = document.createElement("button");
      b.type = "button"; b.className = "secondary"; b.textContent = label;
      b.dataset.action = action; b.dataset.index = i; b.disabled = disabled;
      b.setAttribute("aria-label", label + " " + f.label);
      actions.append(b);
    }
    li.append(text, actions);
    $("fields").append(li);
  });
}
'''),
  sec(1, "rebuild #preview with createElement: a div.field per field with <label for> and an <input id=\"pv-…\" type>; mark required with * and the required attribute; add a submit button", '''
// Builds the live preview form from the field definitions.
function renderPreview() {
  const form = $("preview");
  form.innerHTML = "";
  for (const f of fields) {
    const wrap = document.createElement("div");
    wrap.className = "field";
    const label = document.createElement("label");
    label.htmlFor = "pv-" + f.id;
    label.textContent = f.label;
    if (f.required) { const star = document.createElement("span"); star.className = "req"; star.textContent = " *"; star.setAttribute("aria-hidden", "true"); label.append(star); }
    const input = document.createElement("input");
    input.id = "pv-" + f.id;
    input.name = f.id;
    input.type = f.type;
    input.required = f.required;
    if (f.type === "checkbox") wrap.append(input, label); else wrap.append(label, input);
    form.append(wrap);
  }
  const submit = document.createElement("button");
  submit.textContent = "Submit";
  form.append(submit);
}
'''),
  sec(2, "submit on #field-form adds a field (show the error or clear the form); one click listener on #fields handles up, down and remove", '''
// Connects the builder.
function bindBuilder() {
  $("field-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const r = addField(fields, $("f-label").value, $("f-type").value, $("f-required").checked);
    $("builder-error").textContent = r.ok ? "" : r.error;
    if (!r.ok) return;
    fields = r.fields;
    event.target.reset();
    update();
  });
  $("fields").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-action]");
    if (!b) return;
    const i = Number(b.dataset.index);
    if (b.dataset.action === "up") fields = moveField(fields, i, -1);
    if (b.dataset.action === "down") fields = moveField(fields, i, 1);
    if (b.dataset.action === "remove") fields = removeField(fields, fields[i].id);
    update();
  });
}
'''),
  sec(3, "preventDefault; list the labels of required fields that are empty (or unticked); show \"Missing: …\" or \"Form is complete.\"", '''
// Checks required fields when the preview is submitted.
function bindPreview() {
  $("preview").addEventListener("submit", (event) => {
    event.preventDefault();
    const missing = fields.filter((f) => {
      if (!f.required) return false;
      const input = $("pv-" + f.id);
      return f.type === "checkbox" ? !input.checked : input.value.trim() === "";
    });
    $("preview-status").textContent = missing.length ? "Missing: " + missing.map((f) => f.label).join(", ") : "Form is complete.";
  });
}
'''),
  sec(3, "Export writes JSON.stringify(fields, null, 2) to #json; Import uses parseDefinition and either replaces fields or shows the error", '''
// Connects export and import.
function bindJson() {
  $("export").addEventListener("click", () => {
    $("json").value = JSON.stringify(fields, null, 2);
    $("json-status").textContent = "Exported " + fields.length + " fields.";
  });
  $("import").addEventListener("click", () => {
    const r = parseDefinition($("json").value);
    $("json-status").textContent = r.ok ? "Imported " + r.fields.length + " fields." : r.error;
    if (r.ok) { fields = r.fields; update(); }
  });
}
'''),
  sec(0, "", '''
function update() {
  renderFields();
  renderPreview();
}

update();
bindBuilder();
bindPreview();
bindJson();
'''),
 ],
 tests=[
  dict(stage=1, name="Slugs", kind="value", expr="[slugify('Dietary needs!'), slugify('  E-mail  Address '), slugify('???')]", expect=["dietary-needs", "e-mail-address", ""]),
  dict(stage=2, name="Adding a field", kind="value", expr="addField(SAMPLE_FIELDS, ' Age ', 'number', false).fields[2]", expect={"id": "age", "label": "Age", "type": "number", "required": False}),
  dict(stage=2, name="Refusing bad fields", kind="value", expr="[addField(SAMPLE_FIELDS, '', 'text').error, addField(SAMPLE_FIELDS, 'Colour', 'colour').error, addField(SAMPLE_FIELDS, 'EMAIL', 'text').error]", expect=["Enter a label.", "Choose a field type.", "There is already a field called EMAIL."]),
  dict(stage=2, name="Moving and removing", kind="value", expr="[moveField(SAMPLE_FIELDS, 1, -1).map((f) => f.id), moveField(SAMPLE_FIELDS, 0, -1) === SAMPLE_FIELDS, removeField(SAMPLE_FIELDS, 'name').map((f) => f.id), SAMPLE_FIELDS[0].id]", expect=[["email", "name"], True, ["email"], "name"]),
  dict(stage=3, name="Importing JSON", kind="value", expr="[parseDefinition(JSON.stringify(SAMPLE_FIELDS)).ok, parseDefinition('{oops').error, parseDefinition('[{\"id\":\"a\"}]').error]", expect=[True, "That is not valid JSON.", "The JSON is not a list of fields."]),
 ],
 ui=[
  dict(stage=1, name="The field list and the preview render", kind="check", code="const p = document.querySelector('#preview'); return document.querySelectorAll('#fields li').length === 2 && p.querySelector('label[for=\"pv-email\"]') && p.querySelector('#pv-email').type === 'email' && p.querySelector('#pv-name').required && document.querySelector('[aria-label=\"Up Name\"]').disabled", expectText="2 fields, labelled inputs, Up disabled on the first"),
  dict(stage=2, name="Adding a field updates the preview", kind="check", code="document.querySelector('#f-label').value = 'Age'; document.querySelector('#f-type').value = 'number'; document.querySelector('#field-form').requestSubmit(); return document.querySelectorAll('#fields li').length === 3 && document.querySelector('#pv-age').type === 'number'", expectText="3 fields, #pv-age number input"),
  dict(stage=2, name="A duplicate label is refused", kind="check", code="document.querySelector('#f-label').value = 'name'; document.querySelector('#field-form').requestSubmit(); return document.querySelector('#builder-error').textContent === 'There is already a field called name.'", expectText="duplicate message"),
  dict(stage=2, name="Moving Email up", kind="check", code="document.querySelector('[aria-label=\"Up Email\"]').click(); return document.querySelector('#preview label').textContent.startsWith('Email')", expectText="Email first in the preview"),
  dict(stage=3, name="The preview reports missing required fields", kind="check", code="document.querySelector('#preview').requestSubmit(); const a = document.querySelector('#preview-status').textContent; document.querySelector('#pv-name').value = 'Ana'; document.querySelector('#pv-email').value = 'ana@example.com'; document.querySelector('#preview').requestSubmit(); return a === 'Missing: Email, Name' && document.querySelector('#preview-status').textContent === 'Form is complete.'", expectText="'Missing: Email, Name' then complete"),
  dict(stage=3, name="Export and import round-trip", kind="check", code="document.querySelector('#export').click(); const j = JSON.parse(document.querySelector('#json').value); document.querySelector('#json').value = JSON.stringify(j.slice(0, 1)); document.querySelector('#import').click(); return j.length === 3 && document.querySelectorAll('#fields li').length === 1 && document.querySelector('#json-status').textContent === 'Imported 1 fields.'", expectText="3 exported, 1 imported"),
 ],
 stages=[
  dict(n=1, slug="render", title="Render from definitions", lessons=["lesson-054", "lesson-055", "lesson-067"], goal="Draw the field list and build the preview with DOM methods.", concepts=["createElement", "htmlFor and ids", "attributes from data"],
       steps=["Discover the problem: forms described as data.", "Implement slugify with two replace calls.", "Implement renderFields and renderPreview: every input gets a label.", "Run the tests."]),
  dict(n=2, slug="edit", title="Add, move and remove", lessons=["lesson-059", "lesson-062", "lesson-042"], goal="Edit the definition with a form and delegated buttons.", concepts=["submit events", "delegation with data-action", "array swaps with destructuring"],
       steps=["Implement addField, moveField and removeField.", "Implement bindBuilder.", "Press Run App and design a form.", "Run the tests."]),
  dict(n=3, slug="validate-and-export", title="Validate and export", lessons=["lesson-063", "lesson-069", "lesson-065"], goal="Check the preview's required fields and save the design as JSON.", concepts=["required fields", "JSON.stringify and parse", "validating imported data", "acceptance tests"],
       steps=["Implement bindPreview.", "Implement parseDefinition and bindJson.", "Run all the tests.", "Try an extension challenge."]),
 ],
 troubleshooting=[("Clicking a label does not focus its input.", "Set label.htmlFor to the input's id."), ("Up and Down buttons stop working after a change.", "They are rebuilt on every render; listen on #fields, not on each button."), ("Import accepts nonsense.", "Check the parsed value is an array of complete field objects before using it.")],
 extensions=["Add a select field type with options.", "Add placeholder text to fields.", "Store the design in localStorage."],
 prompts=prompts("Interactive Form Builder", "explain why every generated input needs a matching label element.", "check my import validation for data that could break the preview.", "add a select field type."),
 sampleData={"definition.json": [{"id": "name", "label": "Name", "type": "text", "required": True}, {"id": "email", "label": "Email", "type": "email", "required": True}]},
 demo="document.querySelector('#f-label').value = 'Dietary needs'; document.querySelector('#field-form').requestSubmit();",
)

# ---------------------------------------------------------------- Project 25
P25 = dict(
 number=25, level=3, appTitle="Kanban Task Board", logicFile="board.js",
 logicIntro="board state. Pure functions over an object of columns.",
 appIntro="renders the columns and handles adding and moving cards. You write this file.",
 summary="A three-column Kanban board rendered from state: add cards, move them with keyboard-friendly buttons, respect a work-in-progress limit and save the board.",
 problem="A small team tracks work on sticky notes. They want a digital board with To do, Doing and Done columns, cards that move with buttons (so it works with a keyboard and on phones), a limit on how many cards can be in Doing at once, and a board that is still there tomorrow.",
 scope=SCOPE,
 requirements=["Keep the board as { todo: [], doing: [], done: [] } of { id, title } cards.", "Render each column with a count and its cards; each card has ◀ and ▶ buttons (hidden at the ends) and Delete.", "Add a card to To do, rejecting empty titles.", "Move a card left or right; refuse to move into Doing when it already has 3 cards.", "Announce moves and refusals in a live region.", "Save and load the board."],
 userStories=["As a team member, I want to move a card to Doing.", "As a lead, I want no more than three things in progress.", "As a keyboard user, I want every action to be a button."],
 acceptance=["The board starts with 3 / 2 / 1 cards.", "Adding 'Write tests' gives To do 4 cards.", "Moving a fourth card into Doing is refused with 'Doing already has 3 cards.'"],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Add form, three columns, live region."}, {"name": "State", "file": "board.js", "role": "Add, find, move, remove, counts, WIP limit. Your work."}, {"name": "View and events", "file": "app.js", "role": "Columns, buttons, announcements, storage. Your work."}],
 flow="Click → moveCard / removeCard / addCard(board, …) → ok? board = result, save, render : announce error",
 html='''
<main class="app wide">
  <h1>Kanban Task Board</h1>
  <form id="card-form" class="row" novalidate>
    <div class="field" style="flex:1"><label for="card-title">New card</label><input id="card-title" autocomplete="off"></div>
    <button type="submit">Add to To do</button>
  </form>
  <p id="announce" role="status" class="small"></p>
  <div id="board" class="board"></div>
</main>
''',
 css=".app.wide { max-width: 900px; }\n.board { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }\n@media (max-width: 640px) { .board { grid-template-columns: 1fr; } }\n.column { background: #f4f6fa; border-radius: 10px; padding: 8px; }\n.column h2 { margin: 0 0 6px; font-size: 1rem; }\n.card { background: #fff; border: 1px solid #dde2ea; border-radius: 8px; padding: 6px 8px; margin-bottom: 6px; }\n.card .row { gap: 4px; margin-top: 4px; }\n.card button { padding: 2px 8px; font-size: .85rem; }",
 logic=[
  sec(0, "", '''
const COLUMNS = ["todo", "doing", "done"];
const COLUMN_NAMES = { todo: "To do", doing: "Doing", done: "Done" };
const WIP_LIMIT = 3;
const SAMPLE_BOARD = {
  todo: [{ id: 1, title: "Plan the sprint" }, { id: 2, title: "Fix login bug" }, { id: 3, title: "Update README" }],
  doing: [{ id: 4, title: "Design the logo" }, { id: 5, title: "Write release notes" }],
  done: [{ id: 6, title: "Set up the repository" }],
};
'''),
  sec(1, "the column name that contains the card id, or null", '''
// Which column holds a card.
function columnOf(board, id) {
  return COLUMNS.find((c) => board[c].some((card) => card.id === id)) ?? null;
}
''', ret="null"),
  sec(1, "an object { todo: n, doing: n, done: n }", '''
// Number of cards per column.
function counts(board) {
  return Object.fromEntries(COLUMNS.map((c) => [c, board[c].length]));
}
''', ret="{ todo: 0, doing: 0, done: 0 }"),
  sec(2, "trim; empty → { ok: false, error }; otherwise a new board whose todo has the new card (id = highest id + 1)", '''
// Adds a card to To do. Returns { ok: true, board } or { ok: false, error }.
function addCard(board, title) {
  const clean = title.trim();
  if (clean === "") return { ok: false, error: "Enter a title for the card." };
  const id = Math.max(0, ...COLUMNS.flatMap((c) => board[c].map((card) => card.id))) + 1;
  return { ok: true, board: { ...board, todo: [...board.todo, { id, title: clean }] } };
}
''', ret='{ ok: false, error: "Not written yet." }'),
  sec(2, "direction -1 (left) or +1 (right); refuse at the ends and when the target is doing and already has WIP_LIMIT cards; build a new board", '''
// Moves a card one column left (-1) or right (+1).
function moveCard(board, id, direction) {
  const from = columnOf(board, id);
  if (from === null) return { ok: false, error: "That card does not exist." };
  const to = COLUMNS[COLUMNS.indexOf(from) + direction];
  if (!to) return { ok: false, error: "The card cannot move further." };
  if (to === "doing" && board.doing.length >= WIP_LIMIT) return { ok: false, error: "Doing already has " + WIP_LIMIT + " cards." };
  const card = board[from].find((c) => c.id === id);
  return { ok: true, board: { ...board, [from]: board[from].filter((c) => c.id !== id), [to]: [...board[to], card] }, to };
}
''', ret='{ ok: false, error: "Not written yet." }'),
  sec(2, "a new board without the card", '''
// Removes a card from whichever column holds it.
function removeCard(board, id) {
  return Object.fromEntries(COLUMNS.map((c) => [c, board[c].filter((card) => card.id !== id)]));
}
''', ret="board"),
 ],
 app=[
  sec(0, "", '''
const STORAGE_KEY = "jspa-board";
const $ = (id) => document.querySelector("#" + id);
'''),
  sec(1, "one <section class=\"column\" aria-labelledby> per column with a heading \"To do (3)\" and a list of cards; each card has ◀ and ▶ buttons (not on the first/last column) and Delete, all with data-id and data-action", '''
// Draws the board from state.
function render() {
  const n = counts(board);
  $("board").innerHTML = "";
  COLUMNS.forEach((col, ci) => {
    const section = document.createElement("section");
    section.className = "column";
    section.setAttribute("aria-labelledby", "h-" + col);
    const h = document.createElement("h2");
    h.id = "h-" + col;
    h.textContent = COLUMN_NAMES[col] + " (" + n[col] + ")";
    section.append(h);
    for (const card of board[col]) {
      const div = document.createElement("div");
      div.className = "card";
      div.dataset.id = card.id;
      const title = document.createElement("div");
      title.textContent = card.title;
      const row = document.createElement("div");
      row.className = "row";
      const actions = [];
      if (ci > 0) actions.push(["left", "◀", "Move " + card.title + " to " + COLUMN_NAMES[COLUMNS[ci - 1]]]);
      if (ci < COLUMNS.length - 1) actions.push(["right", "▶", "Move " + card.title + " to " + COLUMN_NAMES[COLUMNS[ci + 1]]]);
      actions.push(["delete", "Delete", "Delete " + card.title]);
      for (const [action, text, label] of actions) {
        const b = document.createElement("button");
        b.type = "button"; b.className = "secondary"; b.textContent = text;
        b.dataset.action = action; b.dataset.id = card.id; b.setAttribute("aria-label", label);
        row.append(b);
      }
      div.append(title, row);
      section.append(div);
    }
    $("board").append(section);
  });
}
'''),
  sec(2, "submit adds a card (announce errors); one click listener on #board handles left, right and delete and announces the result", '''
// Connects the form and the card buttons.
function bindEvents() {
  $("card-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const r = addCard(board, $("card-title").value);
    if (!r.ok) { $("announce").textContent = r.error; return; }
    board = r.board;
    $("card-title").value = "";
    $("announce").textContent = "Card added to To do.";
    update();
  });
  $("board").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-action]");
    if (!b) return;
    const id = Number(b.dataset.id);
    if (b.dataset.action === "delete") {
      board = removeCard(board, id);
      $("announce").textContent = "Card deleted.";
      update();
      return;
    }
    const r = moveCard(board, id, b.dataset.action === "left" ? -1 : 1);
    if (!r.ok) { $("announce").textContent = r.error; return; }
    board = r.board;
    $("announce").textContent = "Moved to " + COLUMN_NAMES[r.to] + ".";
    update();
  });
}
'''),
  sec(3, "save the board as JSON", '''
// Saves the board.
function saveBoard(b) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(b));
}
'''),
  sec(3, "parse safely; the saved value must have all three columns as arrays, otherwise SAMPLE_BOARD", '''
// Loads the board or the sample board.
function loadBoard() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    return saved && COLUMNS.every((c) => Array.isArray(saved[c])) ? saved : SAMPLE_BOARD;
  } catch (e) {
    return SAMPLE_BOARD;
  }
}
''', ret="SAMPLE_BOARD"),
  sec(0, "", '''
function update() {
  saveBoard(board);
  render();
}

let board = loadBoard();
render();
bindEvents();
'''),
 ],
 tests=[
  dict(stage=1, name="Which column holds a card", kind="value", expr="[columnOf(SAMPLE_BOARD, 2), columnOf(SAMPLE_BOARD, 6), columnOf(SAMPLE_BOARD, 99)]", expect=["todo", "done", None]),
  dict(stage=1, name="Counts", kind="value", expr="counts(SAMPLE_BOARD)", expect={"todo": 3, "doing": 2, "done": 1}),
  dict(stage=2, name="Adding a card", kind="value", expr="(() => { const r = addCard(SAMPLE_BOARD, ' Write tests '); return [r.ok, r.board.todo.at(-1), SAMPLE_BOARD.todo.length]; })()", expect=[True, {"id": 7, "title": "Write tests"}, 3]),
  dict(stage=2, name="An empty title is refused", kind="value", expr="addCard(SAMPLE_BOARD, '  ').error", expect="Enter a title for the card."),
  dict(stage=2, name="Moving right and left", kind="value", expr="(() => { const a = moveCard(SAMPLE_BOARD, 1, 1); const b = moveCard(SAMPLE_BOARD, 6, -1); return [a.board.doing.map((c) => c.id), a.board.todo.length, b.board.doing.length, SAMPLE_BOARD.doing.length]; })()", expect=[[4, 5, 1], 2, 3, 2]),
  dict(stage=2, name="Moves that are refused", kind="value", expr="(() => { const full = moveCard(SAMPLE_BOARD, 1, 1).board; return [moveCard(full, 2, 1).error, moveCard(SAMPLE_BOARD, 1, -1).error, moveCard(SAMPLE_BOARD, 6, 1).error, moveCard(SAMPLE_BOARD, 42, 1).error]; })()", expect=["Doing already has 3 cards.", "The card cannot move further.", "The card cannot move further.", "That card does not exist."]),
  dict(stage=2, name="Removing a card", kind="value", expr="counts(removeCard(SAMPLE_BOARD, 4))", expect={"todo": 3, "doing": 1, "done": 1}),
 ],
 ui=[
  dict(stage=1, name="Columns render with counts and buttons", kind="check", code="const hs = [...document.querySelectorAll('.column h2')].map((h) => h.textContent).join(); return hs === 'To do (3),Doing (2),Done (1)' && !document.querySelector('[aria-label=\"Move Plan the sprint to Done\"]') && document.querySelector('[aria-label=\"Move Plan the sprint to Doing\"]') && !document.querySelector('.column:last-child [data-action=\"right\"]')", expectText="To do (3), Doing (2), Done (1); no ▶ in Done"),
  dict(stage=2, name="Adding a card", kind="check", code="document.querySelector('#card-title').value = 'Write tests'; document.querySelector('#card-form').requestSubmit(); return document.querySelector('.column h2').textContent === 'To do (4)' && document.querySelector('#announce').textContent === 'Card added to To do.'", expectText="To do (4)"),
  dict(stage=2, name="Moving a card to Doing", kind="check", code="document.querySelector('[aria-label=\"Move Plan the sprint to Doing\"]').click(); return document.querySelectorAll('.column h2')[1].textContent === 'Doing (3)' && document.querySelector('#announce').textContent === 'Moved to Doing.'", expectText="Doing (3), announced"),
  dict(stage=2, name="The WIP limit is enforced", kind="check", code="document.querySelector('[aria-label=\"Move Fix login bug to Doing\"]').click(); return document.querySelectorAll('.column h2')[1].textContent === 'Doing (3)' && document.querySelector('#announce').textContent === 'Doing already has 3 cards.'", expectText="refused with a message"),
  dict(stage=2, name="Deleting a card", kind="check", code="document.querySelector('[aria-label=\"Delete Update README\"]').click(); return document.querySelector('.column h2').textContent === 'To do (2)'", expectText="To do (2)"),
  dict(stage=3, name="The board is saved", kind="check", code="const b = JSON.parse(localStorage.getItem('jspa-board')); return b && b.todo.length === 2 && b.doing.length === 3", expectText="saved board 2 / 3 / 1"),
  dict(stage=3, name="A broken save falls back to the sample", kind="check", code="localStorage.setItem('jspa-board', '{\"todo\":5}'); const ok = loadBoard() === SAMPLE_BOARD; localStorage.removeItem('jspa-board'); return ok", expectText="SAMPLE_BOARD"),
 ],
 stages=[
  dict(n=1, slug="render", title="Render the board", lessons=["lesson-067", "lesson-054", "lesson-072"], goal="Draw three columns and their cards from state.", concepts=["nested state", "createElement", "accessible labels"],
       steps=["Discover the problem: a board that works without a mouse.", "Implement columnOf and counts.", "Implement render: headings with counts, cards with labelled buttons.", "Run the tests."]),
  dict(n=2, slug="move", title="Add, move, delete", lessons=["lesson-059", "lesson-073", "lesson-065"], goal="Change the board through buttons and announce every result.", concepts=["delegation", "immutable updates with computed keys", "live regions", "business rules"],
       steps=["Implement addCard, moveCard (with the WIP limit) and removeCard.", "Implement bindEvents with one listener on #board.", "Press Run App and move cards with the keyboard.", "Run the tests."]),
  dict(n=3, slug="save", title="Save the board", lessons=["lesson-068", "lesson-069", "lesson-075"], goal="Keep the board between visits.", concepts=["localStorage", "validating saved data", "acceptance tests"],
       steps=["Implement saveBoard and loadBoard.", "Run all the tests.", "Try an extension challenge."]),
 ],
 troubleshooting=[("Moving a card duplicates it.", "Remove it from the old column and add it to the new one in the same new board object."), ("Keyboard focus disappears after a move.", "render() rebuilds the buttons; the live region tells screen-reader users what happened. An extension moves focus to the moved card."), ("The WIP limit lets a fourth card in.", "Check the target column's length before moving.")],
 extensions=["Move focus to the moved card's button after render.", "Add drag and drop as well as the buttons.", "Let the user change the WIP limit."],
 prompts=prompts("Kanban Task Board", "explain how computed property names like [from] help me build the new board.", "check my board for accessibility: labels, announcements and focus.", "move focus to the moved card."),
 sampleData={"board.json": {"todo": [{"id": 1, "title": "Plan the sprint"}], "doing": [], "done": []}},
 demo="document.querySelector('[aria-label=\"Move Plan the sprint to Doing\"]').click();",
)
