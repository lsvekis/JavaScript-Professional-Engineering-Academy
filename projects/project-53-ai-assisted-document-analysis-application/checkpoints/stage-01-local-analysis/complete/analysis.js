// analysis.js · document analysis: local statistics, keywords and entities, two interchangeable AI providers (an offline fixture and the academy's practice AI), a fallback runner and a check that the AI's summary is supported by the document.

// Fictional documents.
const DOCUMENTS = [
  {
    "id": "notes",
    "title": "Design review notes",
    "text": "The design review on 2026-03-12 approved the new onboarding flow. The onboarding pilot has a budget of $4,500 and ends on 2026-04-30. The pilot team will test onboarding with twelve customers. Questions about the pilot go to mira@example.com. Everyone was happy with the fast prototype."
  },
  {
    "id": "complaint",
    "title": "Customer complaint",
    "text": "My order arrived late and the desk lamp was broken. I paid $89.99 on 2026-02-02 and I would like a refund for the lamp. Please reply to ken@example.com. This is the second slow delivery this year, and the delivery tracking never updated."
  },
  {
    "id": "release",
    "title": "Release note",
    "text": "Version 3 adds offline search and faster sync. Sync is now 40% faster on large projects, and search works without a connection. The update ships on 2026-05-06 for every plan. Send feedback about search or sync to support@example.com."
  }
];
// The academy's practice AI (website only). demo-ai-key is a fictional practice key.
// Never put a real API key in browser code: real applications call the AI from their server.
const AI_URL = "https://api.example.com/ai/chat";
const PRACTICE_KEY = "demo-ai-key";
const STOPWORDS = new Set("the and for with this that from your have will about would every there their after without".split(" "));
const NEGATIVE = /\b(bad|slow|broken|late|refund|terrible)\b/i;
const POSITIVE = /\b(good|great|happy|fast|faster|excellent|thanks)\b/i;

// Sentences in a text.
function splitSentences(text) {
  return text.split(/(?<=[.!?])\s+/).map((s) => s.trim()).filter(Boolean);
}

// Counts for a text.
function wordStats(text) {
  const words = (text.match(/\S+/g) || []).length;
  const sentences = splitSentences(text).length;
  return { words, sentences, readingMinutes: words ? Math.max(1, Math.ceil(words / 200)) : 0, avgSentence: sentences ? Math.round((words / sentences) * 10) / 10 : 0 };
}

// The most frequent meaningful words.
function keywords(text, n = 5) {
  const counts = new Map();
  for (const w of text.replace(/[\w.+-]+@[\w-]+(?:\.[\w-]+)+/g, " ").toLowerCase().match(/[a-z]{4,}/g) || []) {
    if (!STOPWORDS.has(w)) counts.set(w, (counts.get(w) || 0) + 1);
  }
  return [...counts].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, n).map(([word, count]) => ({ word, count }));
}

// Facts that can be found without AI.
function extractEntities(text) {
  return {
    emails: text.match(/[\w.+-]+@[\w-]+(?:\.[\w-]+)+/g) || [],
    dates: text.match(/\b\d{4}-\d{2}-\d{2}\b/g) || [],
    amounts: (text.match(/\$\d[\d,]*(?:\.\d{2})?/g) || []).map((a) => Number(a.replace(/[$,]/g, ""))),
  };
}

// One place that builds prompts. Long texts are trimmed at a word boundary.
function buildPrompt(task, text, max = 1200) {
  // TODO (stage 2): 'task: text', trimming text longer than max at the last space before max and adding ' …'
  return "";
}

// A provider that needs no network: predictable answers for tests and offline use.
function createFixtureProvider() {
  // TODO (stage 2): { name: 'Offline fixture', async complete(task, text) }: summarize → first sentence; classify → negative/positive/neutral with NEGATIVE and POSITIVE; tags → 'Tags: ' + top 3 keywords; other tasks throw
  return { name: 'Offline fixture', complete: async () => '' };
}

// The academy's practice AI. fetchFn is injected so tests never call the network.
function createPracticeAiProvider({ fetchFn, url = AI_URL, key = PRACTICE_KEY }) {
  // TODO (stage 2): { name: 'Practice AI', async complete(task, text) }: POST AI_URL with JSON { prompt: buildPrompt(task, text) } and Authorization: Bearer <key>; non-OK → Error('AI request failed (status): message'); return data.reply
  return { name: 'Practice AI', complete: async () => '' };
}

// Runs one task with fallback.
async function runTask(providers, task, text) {
  // TODO (stage 2): try each provider in order; return { text, by: provider.name, failures: ['Name: message', …] }; if all fail throw Error('No provider could answer: …')
  return { text: '', by: '', failures: [] };
}

// The whole analysis: local facts plus AI results, each AI result labelled with its provider.
async function analyzeDocument(text, providers) {
  // TODO (stage 2): await summarize and classify with runTask; return { stats, keywords, entities, summary: { …, check: verifySummary(text, doc) }, sentiment }
  return { stats: wordStats(text), keywords: [], entities: extractEntities(text), summary: { text: '', by: '', failures: [], check: { ok: true, problems: [] } }, sentiment: { text: '', by: '', failures: [] } };
}

// Checks an AI summary against its source before it is trusted.
function verifySummary(summary, source) {
  // TODO (stage 3): problems: 'Summary is empty.', 'Summary is longer than the document.', 'Number n is not in the document.' (numbers without commas), 'Email x is not in the document.'; ok when none
  return { ok: true, problems: [] };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { DOCUMENTS, AI_URL, PRACTICE_KEY, STOPWORDS, NEGATIVE, POSITIVE, splitSentences, wordStats, keywords, extractEntities, buildPrompt, createFixtureProvider, createPracticeAiProvider, runTask, analyzeDocument, verifySummary };
}
