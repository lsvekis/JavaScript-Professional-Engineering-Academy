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
  const last = new Map();
  for (const c of outbox) {
    const id = c.type === "delete" ? c.id : c.note.id;
    last.delete(id);
    last.set(id, c);
  }
  return [...last.values()];
}

// Sends the outbox. Returns { state, message }; a failure keeps every change.
async function sync(state, server) {
  if (state.outbox.length === 0) return { state, message: "Everything is synced." };
  const changes = compactOutbox(state.outbox);
  const n = changes.length + (changes.length === 1 ? " change" : " changes");
  try {
    await server.push(changes);
    return { state: { ...state, outbox: [] }, message: "Synced " + n + "." };
  } catch (e) {
    return { state, message: "Offline: " + n + " waiting." };
  }
}

// Edits a note locally and queues it.
function editNote(state, id, text, now) {
  const t = text.trim();
  if (t === "") return { ok: false, error: "Write something first." };
  const old = state.notes.find((n) => n.id === id);
  if (!old) return { ok: false, error: "Note not found." };
  const note = { ...old, text: t, updated: now };
  return { ok: true, state: { ...state, notes: state.notes.map((n) => (n.id === id ? note : n)), outbox: [...state.outbox, { type: "upsert", note }] } };
}

// Restores saved state, or a fresh one when the text is missing or broken.
function restore(text) {
  try {
    const s = JSON.parse(text);
    return s && Array.isArray(s.notes) && Array.isArray(s.outbox) && Number.isInteger(s.nextId) && s.nextId > 0 ? s : emptyState();
  } catch (e) {
    return emptyState();
  }
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { emptyState, createFakeServer, addNote, deleteNote, compactOutbox, sync, editNote, restore };
}
