// app.js · renders the note list and the editor and handles events. You write this file.

const STORAGE_KEY = "jspa-notes";
const $ = (id) => document.querySelector("#" + id);
const now = () => Date.now();
let selectedId = null;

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

// Shows the selected note in the editor.
function renderEditor() {
  const note = notes.find((n) => n.id === selectedId);
  for (const id of ["title", "body", "delete"]) $(id).disabled = !note;
  $("title").value = note ? note.title : "";
  $("body").value = note ? note.body : "";
  $("words").textContent = note ? wordCount(note.body) + " words" : "Select or create a note.";
}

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

// Connects the search box.
function bindSearch() {
  // TODO (stage 3): re-render the list on every input in the search box
}

// Saves the notes.
function saveNotes(list) {
  // TODO (stage 3): setItem with JSON.stringify
}

// Loads the notes or the samples.
function loadNotes() {
  // TODO (stage 3): parse inside try/catch; fall back to SAMPLE_NOTES
  return SAMPLE_NOTES;
}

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
