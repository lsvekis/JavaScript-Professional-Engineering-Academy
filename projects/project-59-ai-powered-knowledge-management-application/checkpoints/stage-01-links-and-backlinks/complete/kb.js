// kb.js · a knowledge base: wiki links and backlinks, a TF-IDF search index, and question answering that cites its sources, falls back between providers and verifies every citation.

// Fictional team notes. [[Title]] links to another note.
const NOTES = [
  {
    "id": "deploy-checklist",
    "title": "Deploy checklist",
    "tags": [
      "process"
    ],
    "body": "Run the tests before every release. Deploys happen on Tuesdays after the [[Release calendar]] is checked. If a deploy fails, follow the [[Rollback guide]]."
  },
  {
    "id": "rollback-guide",
    "title": "Rollback guide",
    "tags": [
      "process",
      "incidents"
    ],
    "body": "A rollback restores the previous build in about five minutes. Announce the rollback in the team channel. Write a short note in the [[Incident log]]."
  },
  {
    "id": "release-calendar",
    "title": "Release calendar",
    "tags": [
      "process"
    ],
    "body": "Releases go out every second Tuesday. Freeze weeks are listed for December. See the [[Deploy checklist]] for the steps."
  },
  {
    "id": "incident-log",
    "title": "Incident log",
    "tags": [
      "incidents"
    ],
    "body": "Every incident gets a date, an owner and a summary. Review open incidents on Fridays. Link the related [[Rollback guide]] steps."
  },
  {
    "id": "code-review-rules",
    "title": "Code review rules",
    "tags": [
      "quality"
    ],
    "body": "Every pull request needs one approval. Reviewers check tests, naming and accessibility. Large changes are split before review. See the [[Testing handbook]]."
  },
  {
    "id": "onboarding",
    "title": "Onboarding",
    "tags": [
      "people"
    ],
    "body": "New developers read the [[Deploy checklist]] and the [[Code review rules]] in their first week. Ask questions in the team channel."
  }
];
const AI_URL = "https://api.example.com/ai/chat";
// demo-ai-key is the academy's fictional practice key. Never put a real API key in browser code.
const PRACTICE_KEY = "demo-ai-key";
const STOP = new Set("the a an and or of to in on for is are be with after before every each about this that it its by at as from your their what when how does do in".split(" "));
const splitSentences = (text) => text.split(/(?<=[.!?])\s+/).map((s) => s.trim()).filter(Boolean);

// "Deploy checklist" → "deploy-checklist".
function slugify(title) {
  return title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
}

// Titles linked from a note body.
function extractLinks(body) {
  return [...new Set([...body.matchAll(/\[\[([^\]]+)\]\]/g)].map((m) => m[1].trim()))];
}

// The link graph of all notes.
function buildGraph(notes) {
  const ids = new Set(notes.map((n) => n.id));
  const links = {}, backlinks = Object.fromEntries(notes.map((n) => [n.id, []]));
  const broken = [];
  for (const n of notes) {
    links[n.id] = [];
    for (const title of extractLinks(n.body)) {
      const id = slugify(title);
      if (ids.has(id)) {
        links[n.id].push(id);
        backlinks[id].push(n.id);
      } else broken.push({ from: n.id, title });
    }
  }
  return { links, backlinks, broken, count: Object.values(links).reduce((s, l) => s + l.length, 0) };
}

// Words that matter for search.
function tokenize(text) {
  // TODO (stage 2): lower-case words (a-z, 0-9) of 2+ characters that are not in STOP; [[ ]] are ignored
  return [];
}

// A TF-IDF index. Title words count twice.
function buildIndex(notes) {
  // TODO (stage 2): for each note, term counts and length over tokenize(title + ' ' + title + ' ' + body); df = how many notes contain each term; N = notes
  return { docs: [], df: new Map(), N: 0 };
}

// Ranked search results [{ id, score }].
function search(index, query, limit = 5) {
  // TODO (stage 2): score = Σ over unique query terms (count / length) × (ln((N + 1) / (df + 1)) + 1); keep scores above 0, highest first (then by id), rounded to 3 decimals; at most limit
  return [];
}

// A short excerpt for a search result.
function snippet(body, query) {
  // TODO (stage 2): the first sentence (links shown as plain titles) containing a query term, else the first sentence; cut to 80 characters with '…'
  return "";
}

// Checks a new note.
function validateNote(notes, draft) {
  // TODO (stage 2): messages: 'Give the note a title.', 'A note called "x" already exists.' (same slug), 'Write something in the note.'
  return [];
}

// An offline answerer: quotes the matching sentence of each source and cites it.
function createFixtureAnswerer() {
  // TODO (stage 3): { name: 'Offline fixture', async answer({ question, sources }) }: for each source, its first sentence sharing a word with the question (or its first sentence for source 1), without the final punctuation, plus ' [n].'; join with spaces
  return { name: 'Offline fixture', answer: async () => '' };
}

// The academy's practice AI as an answerer. fetchFn is injected.
function createPracticeAnswerer({ fetchFn, url = AI_URL, key = PRACTICE_KEY }) {
  // TODO (stage 3): { name: 'Practice AI', async answer({ sources }) }: POST { prompt: 'summarize: [1] text [2] text …' } with Authorization: Bearer <key>; non-OK → Error('AI request failed (status): message'); return data.reply
  return { name: 'Practice AI', answer: async () => '' };
}

// Checks the citations in an answer.
function verifyAnswer(answer, sourceCount) {
  // TODO (stage 3): problems: 'The answer cites no sources.', 'Citation [n] does not match a source.', 'Sentence k has no citation.'; { ok, problems, cited: sorted unique valid numbers }
  return { ok: true, problems: [], cited: [] };
}

// Answers a question from the notes, with fallback and verification.
async function askQuestion(question, notes, index, answerers) {
  // TODO (stage 3): top 3 search results become sources { n, id, title, text (links as plain titles) }; none → { answer: 'No notes match this question.', by: 'Search', … }; try answerers in order recording failures; return { answer, by, failures, sources, check }
  return { answer: '', by: '', failures: [], sources: [], check: { ok: true, problems: [], cited: [] } };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { NOTES, AI_URL, PRACTICE_KEY, STOP, splitSentences, slugify, extractLinks, buildGraph, tokenize, buildIndex, search, snippet, validateNote, createFixtureAnswerer, createPracticeAnswerer, verifyAnswer, askQuestion };
}
