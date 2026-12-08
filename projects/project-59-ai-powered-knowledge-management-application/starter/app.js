// app.js · draws the note list, the note with its links and backlinks, search results, the question panel with sources, and the new-note form. You write this file.

const KEY = "jspa-kb";
const $ = (id) => document.querySelector("#" + id);
let notes = loadNotes();
let graph, index;
let openId = notes[0].id;
let ready = Promise.resolve();
const fixture = createFixtureAnswerer();
const practice = createPracticeAnswerer({ fetchFn: (...args) => fetch(...args) });
const practiceAvailable = typeof academy === "object";
const byTitle = () => [...notes].sort((a, b) => a.title.localeCompare(b.title));
function refresh() {
  graph = buildGraph(notes);
  index = buildIndex(notes);
}

// The note list or the search results.
function renderList(items) {
  // TODO (stage 1): a button per item (data-open = id) with the title and, when given, a .snippet; 'No notes match.' when empty
}

// Shows one note.
function openNote(id) {
  // TODO (stage 1): show the note: title, '#tag' list, the body with [[links]] as .wiki buttons (data-open) or .missing spans '<title> (missing)', and backlink buttons (or 'No other note links here.')
}

// One line about the link graph.
function renderGraphInfo() {
  // TODO (stage 1): '6 notes · 7 links · missing: Testing handbook' (or '· no missing pages')
}

// Following links.
function bindNotes() {
  // TODO (stage 1): any click on a [data-open] button inside main opens that note
}

// Search as you type.
function bindSearch() {
  // TODO (stage 2): #search input: empty → every note by title; otherwise search(index, query) mapped to { id, title, snippet }
}

// The new-note form.
function bindNewNote() {
  // TODO (stage 2): validateNote; show errors or add { id: slugify(title), title, tags: [], body }, save, refresh, re-render the list and graph line, open the new note, reset
}

// Answerers to try, in order.
function chooseAnswerers() {
  // TODO (stage 3): [practice (only when available and chosen), then fixture]
  return [fixture];
}

// Shows an answer with its sources.
function renderAnswer(r) {
  // TODO (stage 3): #answer, #answer-by ('By <name>' plus ' after: <failures>'), #answer-check ('Checked: every sentence cites a source.' or 'Check failed: …'), and a source list 'Title' buttons (data-open)
}

// Asking questions.
function bindAsk() {
  // TODO (stage 3): Ask → ready = askQuestion(…) with aria-busy on #answer-box and the button disabled; render the result or the error; disable the practice option when it is not available
}

// Loads saved notes.
function loadNotes() {
  // TODO (stage 3): parse KEY in try/catch; use it when it is a non-empty array of notes with id, title, tags and body; otherwise a copy of NOTES
  return structuredClone(NOTES);
}

refresh();
bindNotes();
bindSearch();
bindNewNote();
bindAsk();
renderList(byTitle());
renderGraphInfo();
openNote(openId);
