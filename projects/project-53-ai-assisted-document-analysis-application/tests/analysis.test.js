// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/analysis.js")));
const { AI_URL, DOCUMENTS, NEGATIVE, POSITIVE, PRACTICE_KEY, STOPWORDS, analyzeDocument, buildPrompt, createFixtureProvider, createPracticeAiProvider, extractEntities, keywords, runTask, splitSentences, verifySummary, wordStats } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Sentences and stats", () => {
  same([splitSentences('One. Two? Version 3.5 is out! Done'), wordStats(DOCUMENTS[0].text), wordStats('')], [["One.", "Two?", "Version 3.5 is out!", "Done"], {"words": 45, "sentences": 5, "readingMinutes": 1, "avgSentence": 9}, {"words": 0, "sentences": 0, "readingMinutes": 0, "avgSentence": 0}]);
});
test("Stage 1: Keywords", () => {
  same([keywords(DOCUMENTS[0].text, 3), keywords(DOCUMENTS[2].text, 2)], [[{"word": "onboarding", "count": 3}, {"word": "pilot", "count": 3}, {"word": "approved", "count": 1}], [{"word": "search", "count": 3}, {"word": "sync", "count": 3}]]);
});
test("Stage 1: Entities", () => {
  same([extractEntities(DOCUMENTS[1].text), extractEntities('Pay $1,200.50 to a.b@example.co.uk by 2026-01-31.')], [{"emails": ["ken@example.com"], "dates": ["2026-02-02"], "amounts": [89.99]}, {"emails": ["a.b@example.co.uk"], "dates": ["2026-01-31"], "amounts": [1200.5]}]);
});
test("Stage 2: Prompts are trimmed at a word", () => {
  same([buildPrompt('summarize', '  Short   text. '), buildPrompt('summarize', 'alpha beta gamma delta', 14)], ["summarize: Short text.", "summarize: alpha beta …"]);
});
test("Stage 2: The fixture provider", async () => {
  same(await (await (async () => { const f = createFixtureProvider(); let err = ''; try { await f.complete('translate', 'x'); } catch (e) { err = e.message; } return [await f.complete('summarize', DOCUMENTS[1].text), await f.complete('classify', DOCUMENTS[1].text), await f.complete('classify', DOCUMENTS[2].text), await f.complete('classify', 'The meeting is on Monday.'), await f.complete('tags', DOCUMENTS[0].text), err]; })()), ["My order arrived late and the desk lamp was broken.", "negative", "positive", "neutral", "Tags: onboarding, pilot, approved", "The fixture cannot do translate."]);
});
test("Stage 2: The practice AI provider sends a proper request", async () => {
  same(await (await (async () => { const calls = []; const fake = async (url, init) => { calls.push([url, init.method, init.headers.Authorization, JSON.parse(init.body).prompt]); return { ok: true, status: 200, json: async () => ({ reply: 'A summary.' }) }; }; const p = createPracticeAiProvider({ fetchFn: fake }); const reply = await p.complete('summarize', 'Hello there.'); const failing = createPracticeAiProvider({ fetchFn: async () => ({ ok: false, status: 429, json: async () => ({ error: 'Rate limit' }) }) }); let err = ''; try { await failing.complete('classify', 'x'); } catch (e) { err = e.message; } return [reply, calls, err]; })()), ["A summary.", [["https://api.example.com/ai/chat", "POST", "Bearer demo-ai-key", "summarize: Hello there."]], "AI request failed (429): Rate limit"]);
});
test("Stage 2: Fallback across providers", async () => {
  same(await (await (async () => { const down = { name: 'Down', complete: async () => { throw new Error('offline'); } }; const r = await runTask([down, createFixtureProvider()], 'classify', 'great work'); let err = ''; try { await runTask([down], 'classify', 'x'); } catch (e) { err = e.message; } return [r, err]; })()), [{"text": "positive", "by": "Offline fixture", "failures": ["Down: offline"]}, "No provider could answer: Down: offline"]);
});
test("Stage 3: Verifying summaries", () => {
  same([verifySummary('The pilot budget is $4,500 and ends 2026-04-30.', DOCUMENTS[0].text), verifySummary('The pilot budget is $5,000. Ask lee@example.com.', DOCUMENTS[0].text), verifySummary('', 'abc'), verifySummary('a much longer text', 'short')], [{"ok": true, "problems": []}, {"ok": false, "problems": ["Number 5000 is not in the document.", "Email lee@example.com is not in the document."]}, {"ok": false, "problems": ["Summary is empty."]}, {"ok": false, "problems": ["Summary is longer than the document."]}]);
});
test("Stage 3: The full analysis", async () => {
  same(await (await (async () => { const r = await analyzeDocument(DOCUMENTS[0].text, [createFixtureProvider()]); return [r.summary.text, r.summary.check.ok, r.sentiment.text, r.stats.words, r.entities.amounts]; })()), ["The design review on 2026-03-12 approved the new onboarding flow.", true, "positive", 45, [4500]]);
});
