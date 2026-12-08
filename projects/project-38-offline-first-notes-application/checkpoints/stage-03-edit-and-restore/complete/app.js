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
  $("notes").replaceChildren(...state.notes.map((n) => {
    const li = document.createElement("li");
    const text = Object.assign(document.createElement("span"), { textContent: n.text });
    const edit = Object.assign(document.createElement("button"), { type: "button", className: "secondary", textContent: "Edit" });
    const del = Object.assign(document.createElement("button"), { type: "button", className: "secondary", textContent: "Delete" });
    edit.dataset.edit = n.id;
    del.dataset.delete = n.id;
    li.append(text, edit, del);
    return li;
  }));
  $("pending").textContent = state.outbox.length + " waiting";
}

// Connects the form and the list buttons.
function bindNotes() {
  $("note-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const r = editing ? editNote(state, editing, $("text").value, Date.now()) : addNote(state, $("text").value, Date.now());
    $("note-error").textContent = r.ok ? "" : r.error;
    if (!r.ok) return;
    commit(r.state);
    editing = null;
    $("text").value = "";
    $("save").textContent = "Add note";
    $("text-label").textContent = "New note";
  });
  $("notes").addEventListener("click", (event) => {
    const del = event.target.closest("[data-delete]");
    const edit = event.target.closest("[data-edit]");
    if (del) commit(deleteNote(state, del.dataset.delete));
    if (edit) {
      editing = edit.dataset.edit;
      $("text").value = state.notes.find((n) => n.id === editing).text;
      $("save").textContent = "Save changes";
      $("text-label").textContent = "Edit note";
      $("text").focus();
    }
  });
}

// Syncs and reports the result.
async function runSync() {
  $("sync-status").textContent = "Syncing…";
  const r = await sync(state, server);
  commit(r.state);
  $("sync-status").textContent = r.message;
}

// Connects Sync now and the connection switch.
function bindSync() {
  $("sync").addEventListener("click", () => {
    ready = runSync();
  });
  $("online").addEventListener("change", () => {
    server.online = $("online").checked;
    if (server.online) ready = runSync();
    else $("sync-status").textContent = "Offline. Changes are saved on this device.";
  });
}

let state = restore(localStorage.getItem(KEY));
bindNotes();
bindSync();
render();
