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
  $("results").replaceChildren(...(items.length ? items.map((item) => {
    const li = document.createElement("li");
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: item.title });
    b.dataset.open = item.id;
    if (item.snippet) b.append(Object.assign(document.createElement("span"), { className: "snippet", textContent: item.snippet }));
    li.append(b);
    return li;
  }) : [Object.assign(document.createElement("li"), { textContent: "No notes match." })]));
}

// Shows one note.
function openNote(id) {
  const note = notes.find((n) => n.id === id);
  if (!note) return;
  openId = id;
  $("note-title").textContent = note.title;
  $("note-tags").textContent = note.tags.map((t) => "#" + t).join(" ");
  const ids = new Set(notes.map((n) => n.id));
  $("note-body").replaceChildren(...note.body.split(/(\[\[[^\]]+\]\])/).filter(Boolean).map((part) => {
    const m = /^\[\[([^\]]+)\]\]$/.exec(part);
    if (!m) return document.createTextNode(part);
    const target = slugify(m[1]);
    if (!ids.has(target)) return Object.assign(document.createElement("span"), { className: "missing", textContent: m[1] + " (missing)" });
    const b = Object.assign(document.createElement("button"), { type: "button", className: "wiki", textContent: m[1] });
    b.dataset.open = target;
    return b;
  }));
  const back = graph.backlinks[id] || [];
  $("backlinks").replaceChildren(...(back.length ? back.map((from) => {
    const li = document.createElement("li");
    const b = Object.assign(document.createElement("button"), { type: "button", className: "wiki", textContent: notes.find((n) => n.id === from).title });
    b.dataset.open = from;
    li.append(b);
    return li;
  }) : [Object.assign(document.createElement("li"), { textContent: "No other note links here." })]));
}

// One line about the link graph.
function renderGraphInfo() {
  const missing = [...new Set(graph.broken.map((b) => b.title))];
  $("graph-info").textContent = notes.length + " notes · " + graph.count + " links · " + (missing.length ? "missing: " + missing.join(", ") : "no missing pages");
}

// Following links.
function bindNotes() {
  document.querySelector("main").addEventListener("click", (event) => {
    const b = event.target.closest("[data-open]");
    if (b) openNote(b.dataset.open);
  });
}

// Search as you type.
function bindSearch() {
  $("search").addEventListener("input", () => {
    const q = $("search").value;
    if (!q.trim()) return renderList(byTitle());
    renderList(search(index, q).map((r) => {
      const note = notes.find((n) => n.id === r.id);
      return { id: r.id, title: note.title, snippet: snippet(note.body, q) };
    }));
  });
}

// The new-note form.
function bindNewNote() {
  $("new-note").addEventListener("submit", (event) => {
    event.preventDefault();
    const draft = { title: $("new-title").value.trim(), body: $("new-body").value.trim() };
    const errors = validateNote(notes, draft);
    $("new-errors").replaceChildren(...errors.map((e) => Object.assign(document.createElement("li"), { textContent: e })));
    if (errors.length) return;
    notes = [...notes, { id: slugify(draft.title), title: draft.title, tags: [], body: draft.body }];
    localStorage.setItem(KEY, JSON.stringify(notes));
    refresh();
    renderList(byTitle());
    renderGraphInfo();
    openNote(slugify(draft.title));
    $("new-note").reset();
  });
}

// Answerers to try, in order.
function chooseAnswerers() {
  return $("answerer").value === "practice" && practiceAvailable ? [practice, fixture] : [fixture];
}

// Shows an answer with its sources.
function renderAnswer(r) {
  $("answer").textContent = r.answer;
  $("answer-by").textContent = "By " + r.by + (r.failures.length ? " after: " + r.failures.join("; ") : "");
  $("answer-check").className = r.check.ok ? "ok" : "warn";
  $("answer-check").textContent = !r.sources.length ? "" : r.check.ok ? "Checked: every sentence cites a source." : "Check failed: " + r.check.problems.join(" ");
  $("sources").replaceChildren(...r.sources.map((s) => {
    const li = document.createElement("li");
    const b = Object.assign(document.createElement("button"), { type: "button", className: "wiki", textContent: s.title });
    b.dataset.open = s.id;
    li.append(b);
    return li;
  }));
}

// Asking questions.
function bindAsk() {
  if (!practiceAvailable) $("answerer").querySelector("[value=practice]").disabled = true;
  $("ask").addEventListener("click", () => {
    $("answer-box").setAttribute("aria-busy", "true");
    $("ask").disabled = true;
    ready = askQuestion($("question").value, notes, index, chooseAnswerers())
      .then(renderAnswer)
      .catch((error) => {
        $("answer").textContent = error.message;
      })
      .finally(() => {
        $("answer-box").setAttribute("aria-busy", "false");
        $("ask").disabled = false;
      });
  });
}

// Loads saved notes.
function loadNotes() {
  try {
    const s = JSON.parse(localStorage.getItem(KEY));
    if (Array.isArray(s) && s.length && s.every((n) => n && typeof n.id === "string" && typeof n.title === "string" && Array.isArray(n.tags) && typeof n.body === "string")) return s;
  } catch (e) {
    // fall through to the sample notes
  }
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
