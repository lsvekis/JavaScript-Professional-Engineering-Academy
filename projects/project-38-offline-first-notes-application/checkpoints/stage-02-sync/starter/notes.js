// notes.js · offline-first notes. Every change is saved locally first and queued in an outbox; sync sends the queue when the server can be reached.

// A fake sync server (provided). It keeps notes in memory and can be switched offline.
function createFakeServer() {
  const notes = new Map();
  return {
    online: true,
    pushes: 0,
    async push(changes) {
      await Promise.resolve();
      if (!this.online) throw new Error("Network unavailable");
      this.pushes++;
      for (const c of changes) {
        if (c.type === "delete") notes.delete(c.id);
        else notes.set(c.note.id, { ...c.note });
      }
      return { accepted: changes.length };
    },
    all() {
      return [...notes.values()];
    },
  };
}
// A new, empty state.
const emptyState = () => ({ notes: [], outbox: [], nextId: 1 });

// Adds a note locally and queues it.
function addNote(state, text, now) {
  const t = text.trim();
  if (t === "") return { ok: false, error: "Write something first." };
  const note = { id: "n" + state.nextId, text: t, updated: now };
  return { ok: true, state: { notes: [...state.notes, note], outbox: [...state.outbox, { type: "upsert", note }], nextId: state.nextId + 1 } };
}

// Deletes a note locally and queues the delete.
function deleteNote(state, id) {
  return { ...state, notes: state.notes.filter((n) => n.id !== id), outbox: [...state.outbox, { type: "delete", id }] };
}

// The last change per note: three edits become one upsert.
function compactOutbox(outbox) {
  // TODO (stage 2): keep only the last change for each note id (the id is c.id for deletes, c.note.id for upserts), in the order of those last changes
  return outbox;
}

// Sends the outbox. Returns { state, message }; a failure keeps every change.
async function sync(state, server) {
  // TODO (stage 2): empty outbox → 'Everything is synced.'; otherwise push the compacted changes: success → outbox [] and 'Synced n change(s).'; failure → same state and 'Offline: n change(s) waiting.'
  return { state, message: "Not written yet." };
}

// Edits a note locally and queues it.
function editNote(state, id, text, now) {
  // TODO (stage 3): trim; empty → error; otherwise replace the note's text and updated time and queue an upsert; unknown id → { ok: false, error: 'Note not found.' }
  return { ok: false, error: "Not written yet." };
}

// Restores saved state, or a fresh one when the text is missing or broken.
function restore(text) {
  // TODO (stage 3): JSON.parse in try/catch; valid when notes and outbox are arrays and nextId is a positive integer; otherwise emptyState()
  return emptyState();
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { emptyState, createFakeServer, addNote, deleteNote, compactOutbox, sync, editNote, restore };
}
