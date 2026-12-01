// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/notes.js")));
const { SAMPLE_NOTES, createNote, deleteNote, searchNotes, sortNotes, updateNote, wordCount } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Newest first, without changing the original", () => {
  same([sortNotes(SAMPLE_NOTES).map((n) => n.id), SAMPLE_NOTES[0].id], [[1, 3, 2], 1]);
});
test("Stage 1: Word counts", () => {
  same([wordCount('Milk, eggs and coffee'), wordCount('  one   two '), wordCount('   ')], [4, 2, 0]);
});
test("Stage 2: Creating a note", () => {
  same((() => { const r = createNote(SAMPLE_NOTES, 5000); return [r.notes.length, r.note]; })(), [4, {"id": 4, "title": "Untitled", "body": "", "updated": 5000}]);
});
test("Stage 2: Updating a note", () => {
  same(updateNote(SAMPLE_NOTES, 2, { body: 'Changed' }, 9000)[1], {"id": 2, "title": "Ideas", "body": "Changed", "updated": 9000});
});
test("Stage 2: Deleting a note", () => {
  same(deleteNote(SAMPLE_NOTES, 1).map((n) => n.id), [2, 3]);
});
test("Stage 3: Search titles and bodies", () => {
  same([searchNotes(SAMPLE_NOTES, 'MILK').map((n) => n.title), searchNotes(SAMPLE_NOTES, 'meet').map((n) => n.id), searchNotes(SAMPLE_NOTES, '').length], [["Shopping"], [3], 3]);
});
