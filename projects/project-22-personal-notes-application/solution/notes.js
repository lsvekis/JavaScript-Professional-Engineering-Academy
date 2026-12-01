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
  const note = { id: notes.reduce((m, n) => Math.max(m, n.id), 0) + 1, title: "Untitled", body: "", updated: now };
  return { notes: [...notes, note], note };
}

// Applies changes ({ title } and/or { body }) to one note.
function updateNote(notes, id, changes, now) {
  return notes.map((n) => (n.id === id ? { ...n, ...changes, updated: now } : n));
}

// Removes a note.
function deleteNote(notes, id) {
  return notes.filter((n) => n.id !== id);
}

// Notes matching a search.
function searchNotes(notes, query) {
  const q = query.trim().toLowerCase();
  if (q === "") return notes;
  return notes.filter((n) => (n.title + " " + n.body).toLowerCase().includes(q));
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { SAMPLE_NOTES, sortNotes, wordCount, createNote, updateNote, deleteNote, searchNotes };
}
