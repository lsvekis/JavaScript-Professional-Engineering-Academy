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
  const clean = text.trim().replace(/\s+/g, " ");
  if (clean.length <= max) return task + ": " + clean;
  const cut = clean.slice(0, max);
  return task + ": " + cut.slice(0, cut.lastIndexOf(" ") > 0 ? cut.lastIndexOf(" ") : max) + " …";
}

// A provider that needs no network: predictable answers for tests and offline use.
function createFixtureProvider() {
  return {
    name: "Offline fixture",
    async complete(task, text) {
      if (task === "summarize") return splitSentences(text)[0] || "";
      if (task === "classify") return NEGATIVE.test(text) ? "negative" : POSITIVE.test(text) ? "positive" : "neutral";
      if (task === "tags") return "Tags: " + keywords(text, 3).map((k) => k.word).join(", ");
      throw new Error("The fixture cannot do " + task + ".");
    },
  };
}

// The academy's practice AI. fetchFn is injected so tests never call the network.
function createPracticeAiProvider({ fetchFn, url = AI_URL, key = PRACTICE_KEY }) {
  return {
    name: "Practice AI",
    async complete(task, text) {
      const response = await fetchFn(url, {
        method: "POST",
        headers: { "Content-Type": "application/json", Authorization: "Bearer " + key },
        body: JSON.stringify({ prompt: buildPrompt(task, text) }),
      });
      const data = await response.json().catch(() => ({}));
      if (!response.ok) throw new Error("AI request failed (" + response.status + "): " + (data.error || "no details"));
      return String(data.reply ?? "");
    },
  };
}

// Runs one task with fallback.
async function runTask(providers, task, text) {
  const failures = [];
  for (const p of providers) {
    try {
      return { text: await p.complete(task, text), by: p.name, failures };
    } catch (error) {
      failures.push(p.name + ": " + error.message);
    }
  }
  throw new Error("No provider could answer: " + failures.join("; "));
}

// The whole analysis: local facts plus AI results, each AI result labelled with its provider.
async function analyzeDocument(text, providers) {
  const summary = await runTask(providers, "summarize", text);
  const sentiment = await runTask(providers, "classify", text);
  return { stats: wordStats(text), keywords: keywords(text), entities: extractEntities(text), summary: { ...summary, check: verifySummary(summary.text, text) }, sentiment };
}

// Checks an AI summary against its source before it is trusted.
function verifySummary(summary, source) {
  const problems = [];
  const s = String(summary || "").trim();
  if (!s) problems.push("Summary is empty.");
  if (s.length > source.trim().length) problems.push("Summary is longer than the document.");
  const numbers = (t) => (t.replace(/[\w.+-]+@[\w-]+(?:\.[\w-]+)+/g, " ").match(/\d[\d,]*(?:\.\d+)?/g) || []).map((n) => Number(n.replace(/,/g, "")));
  const known = new Set(numbers(source));
  for (const n of new Set(numbers(s))) if (!known.has(n)) problems.push("Number " + n + " is not in the document.");
  for (const e of extractEntities(s).emails) if (!source.includes(e)) problems.push("Email " + e + " is not in the document.");
  return { ok: problems.length === 0, problems };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { DOCUMENTS, AI_URL, PRACTICE_KEY, STOPWORDS, NEGATIVE, POSITIVE, splitSentences, wordStats, keywords, extractEntities, buildPrompt, createFixtureProvider, createPracticeAiProvider, runTask, analyzeDocument, verifySummary };
}
