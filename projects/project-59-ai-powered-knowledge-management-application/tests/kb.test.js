// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/kb.js")));
const { AI_URL, NOTES, PRACTICE_KEY, STOP, askQuestion, buildGraph, buildIndex, createFixtureAnswerer, createPracticeAnswerer, extractLinks, search, slugify, snippet, splitSentences, tokenize, validateNote, verifyAnswer } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Slugs and links", () => {
  same([slugify('  Deploy checklist! '), slugify('Q&A: 2026'), extractLinks('See [[Rollback guide]] and [[ Rollback guide ]] or [[Incident log]].'), extractLinks('no links')], ["deploy-checklist", "q-a-2026", ["Rollback guide", "Incident log"], []]);
});
test("Stage 1: The link graph", () => {
  same((() => { const g = buildGraph(NOTES); return [g.links['deploy-checklist'], g.backlinks['rollback-guide'], g.backlinks['onboarding'], g.broken, g.count]; })(), [["release-calendar", "rollback-guide"], ["deploy-checklist", "incident-log"], [], [{"from": "code-review-rules", "title": "Testing handbook"}], 7]);
});
test("Stage 2: Tokens and the index", () => {
  same((() => { const i = buildIndex(NOTES); return [tokenize('What happens when a [[Deploy]] fails, in 2026?'), i.N, i.df.get('rollback'), i.docs[1].tf.get('rollback'), i.docs[1].length]; })(), [["happens", "deploy", "fails", "2026"], 6, 3, 4, 19]);
});
test("Stage 2: Ranked search", () => {
  same((() => { const i = buildIndex(NOTES); return [search(i, 'rollback').map((r) => r.id), search(i, 'deploy fails').map((r) => r.id), search(i, 'the and of'), search(i, 'team channel', 1)]; })(), [["rollback-guide", "incident-log", "deploy-checklist"], ["deploy-checklist", "onboarding", "release-calendar"], [], [{"id": "onboarding", "score": 0.231}]]);
});
test("Stage 2: Snippets and new notes", () => {
  same([snippet(NOTES[0].body, 'rollback'), snippet(NOTES[2].body, 'zzz'), validateNote(NOTES, { title: ' ', body: '' }), validateNote(NOTES, { title: 'Rollback Guide', body: 'x' }), validateNote(NOTES, { title: 'Testing handbook', body: 'Write tests first.' })], ["If a deploy fails, follow the Rollback guide.", "Releases go out every second Tuesday.", ["Give the note a title.", "Write something in the note."], ["A note called \"Rollback Guide\" already exists."], []]);
});
test("Stage 3: Verifying citations", () => {
  same([verifyAnswer('Run the tests [1]. Roll back fast [2].', 3), verifyAnswer('Run the tests. Roll back [4].', 3), verifyAnswer('No idea.', 2)], [{"ok": true, "problems": [], "cited": [1, 2]}, {"ok": false, "problems": ["Citation [4] does not match a source.", "Sentence 1 has no citation."], "cited": []}, {"ok": false, "problems": ["The answer cites no sources."], "cited": []}]);
});
test("Stage 3: Answering with sources", async () => {
  same(await (await (async () => { const i = buildIndex(NOTES); const r = await askQuestion('What happens when a deploy fails?', NOTES, i, [createFixtureAnswerer()]); const none = await askQuestion('zebra', NOTES, i, [createFixtureAnswerer()]); return [r.sources.map((s) => s.n + ':' + s.id), r.answer, r.check.ok, none.answer]; })()), [["1:deploy-checklist", "2:onboarding", "3:release-calendar"], "If a deploy fails, follow the Rollback guide [1]. New developers read the Deploy checklist and the Code review rules in their first week [2]. See the Deploy checklist for the steps [3].", true, "No notes match this question."]);
});
test("Stage 3: Fallback and the practice AI request", async () => {
  same(await (await (async () => { const calls = []; const ok = createPracticeAnswerer({ fetchFn: async (url, init) => { calls.push([url, init.headers.Authorization, JSON.parse(init.body).prompt]); return { ok: true, status: 200, json: async () => ({ reply: '[1] A rollback restores the previous build.' }) }; } }); const reply = await ok.answer({ sources: [{ n: 1, text: 'A rollback restores the previous build.' }] }); const down = createPracticeAnswerer({ fetchFn: async () => ({ ok: false, status: 401, json: async () => ({ error: 'Missing key' }) }) }); const r = await askQuestion('rollback', NOTES, buildIndex(NOTES), [down, createFixtureAnswerer()]); return [reply, calls, r.by, r.failures]; })()), ["[1] A rollback restores the previous build.", [["https://api.example.com/ai/chat", "Bearer demo-ai-key", "summarize: [1] A rollback restores the previous build."]], "Offline fixture", ["Practice AI: AI request failed (401): Missing key"]]);
});
