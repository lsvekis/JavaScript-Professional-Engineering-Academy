// app.js · renders the note list and the editor and handles events. You write this file.

const STORAGE_KEY = "jspa-notes";
const $ = (id) => document.querySelector("#" + id);
const now = () => Date.now();
let selectedId = null;

// Draws the note list.
function renderList() {
  // TODO (stage 1): clear #note-list; one <li> per note (search, then sortNotes) with a <button data-id> holding the title and a short preview; mark the selected one
}

// Shows the selected note in the editor.
function renderEditor() {
  // TODO (stage 1): fill #title and #body from the selected note (or empty and disabled when none) and show the word count
}

// Connects the list, the editor and the buttons.
function bindEvents() {
  // TODO (stage 2): click on the list selects a note; New note creates and selects one and focuses the title; typing in title/body updates the note; Delete removes it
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
