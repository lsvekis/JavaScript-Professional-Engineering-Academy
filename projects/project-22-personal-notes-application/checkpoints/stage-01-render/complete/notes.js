// notes.js · note state. Pure functions over an array of notes; the clock is passed in so tests are repeatable.

// Sample notes (fictional). updated is a timestamp in milliseconds.
const SAMPLE_NOTES = [
  { id: 1, title: "Shopping", body: "Milk, eggs and coffee", updated: 3000 },
  { id: 2, title: "Ideas", body: "A plant-watering reminder app", updated: 1000 },
  { id: 3, title: "Meeting", body: "Ask about the project timeline", updated: 2000 },
];

// Notes, newest first (a copy).
function sortNotes(notes) {
  return [...notes].sort((a, b) => b.updated - a.updated);
}

// Number of words in a text.
function wordCount(text) {
  const clean = text.trim();
  return clean === "" ? 0 : clean.split(/\s+/).length;
}

// Creates an empty note. Returns { notes, note }.
function createNote(notes, now) {
  // TODO (stage 2): return { notes: new array with the note added, note } where note = { id: highest + 1, title: "Untitled", body: "", updated: now }
  return { notes, note: null };
}

// Applies changes ({ title } and/or { body }) to one note.
function updateNote(notes, id, changes, now) {
  // TODO (stage 2): map to a copy where the note with this id gets the changes and updated = now
  return notes;
}

// Removes a note.
function deleteNote(notes, id) {
  // TODO (stage 2): filter out the note
  return notes;
}

// Notes matching a search.
function searchNotes(notes, query) {
  // TODO (stage 3): keep notes whose title or body includes the query, ignoring capitals
  return notes;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { SAMPLE_NOTES, sortNotes, wordCount, createNote, updateNote, deleteNote, searchNotes };
}
