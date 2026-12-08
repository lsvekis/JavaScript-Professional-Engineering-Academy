// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/notes.js")));
const { addNote, compactOutbox, createFakeServer, deleteNote, editNote, emptyState, restore, sync } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Adding queues an upsert", () => {
  same((() => { const r = addNote(emptyState(), '  Buy milk ', 100); return [r.state.notes, r.state.outbox.map((c) => c.type), r.state.nextId]; })(), [[{"id": "n1", "text": "Buy milk", "updated": 100}], ["upsert"], 2]);
});
test("Stage 1: Empty notes are refused; deletes are queued", () => {
  same((() => { const s = addNote(emptyState(), 'A', 1).state; const d = deleteNote(s, 'n1'); return [addNote(s, '  ', 2).error, d.notes.length, d.outbox.at(-1)]; })(), ["Write something first.", 0, {"type": "delete", "id": "n1"}]);
});
test("Stage 2: Compacting the outbox", () => {
  same(compactOutbox([{ type: 'upsert', note: { id: 'n1', text: 'a' } }, { type: 'upsert', note: { id: 'n2', text: 'b' } }, { type: 'upsert', note: { id: 'n1', text: 'c' } }, { type: 'delete', id: 'n2' }]).map((c) => c.type + ':' + (c.id || c.note.id + '=' + c.note.text)), ["upsert:n1=c", "delete:n2"]);
});
test("Stage 2: Sync success empties the outbox", async () => {
  same(await ((async () => { const server = createFakeServer(); let s = addNote(emptyState(), 'A', 1).state; s = addNote(s, 'B', 2).state; const r = await sync(s, server); const again = await sync(r.state, server); return [r.message, r.state.outbox.length, server.all().length, again.message]; })()), ["Synced 2 changes.", 0, 2, "Everything is synced."]);
});
test("Stage 2: Sync failure keeps every change", async () => {
  same(await ((async () => { const server = createFakeServer(); server.online = false; const s = addNote(emptyState(), 'A', 1).state; const r = await sync(s, server); return [r.message, r.state.outbox.length, server.pushes]; })()), ["Offline: 1 change waiting.", 1, 0]);
});
test("Stage 3: Editing", () => {
  same((() => { const s = addNote(emptyState(), 'A', 1).state; const r = editNote(s, 'n1', ' B ', 5); return [r.state.notes[0], r.state.outbox.length, editNote(s, 'n9', 'x', 1).error, editNote(s, 'n1', '', 1).error]; })(), [{"id": "n1", "text": "B", "updated": 5}, 2, "Note not found.", "Write something first."]);
});
test("Stage 3: Restoring saved state", () => {
  same([restore(JSON.stringify({ notes: [], outbox: [], nextId: 4 })).nextId, restore('{oops').nextId, restore(null).notes.length, restore('{"notes":5}').nextId], [4, 1, 0, 1]);
});
