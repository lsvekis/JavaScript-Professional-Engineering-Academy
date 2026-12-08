// app.js · draws the notes and the sync status, and handles the form, the connection switch and saving. You write this file.

const KEY = "jspa-offline-notes";
const $ = (id) => document.querySelector("#" + id);
const server = createFakeServer();
let editing = null; // id of the note being edited
let ready = Promise.resolve();
// Saves locally first, then redraws.
function commit(next) {
  state = next;
  localStorage.setItem(KEY, JSON.stringify(state));
  render();
}

// Draws the notes and the outbox size.
function render() {
  // TODO (stage 1): one <li> per note: a <span> with the text, an Edit button and a Delete button (data-id); #pending '<n> waiting'
}

// Connects the form and the list buttons.
function bindNotes() {
  // TODO (stage 1): submit: addNote (or editNote when editing); show errors; on success commit, clear the box and leave edit mode. Clicks on [data-delete] delete; clicks on [data-edit] load the text and switch the button to 'Save changes'
}

// Syncs and reports the result.
async function runSync() {
  // TODO (stage 2): await sync(state, server); commit the returned state; show the message in #sync-status
}

// Connects Sync now and the connection switch.
function bindSync() {
  // TODO (stage 2): #sync click → ready = runSync(); #online change sets server.online and, when it becomes true, ready = runSync()
}

let state = restore(localStorage.getItem(KEY));
bindNotes();
bindSync();
render();
