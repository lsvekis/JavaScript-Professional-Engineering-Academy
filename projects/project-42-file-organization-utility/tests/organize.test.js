// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
// The browser loads memory-fs.js first as a script; in Node its values become globals the same way.
Object.assign(globalThis, require(path.join(__dirname, "../solution/memory-fs.js")));
const lib = Object.assign({}, require(path.join(__dirname, "../solution/memory-fs.js")), require(path.join(__dirname, "../solution/organize.js")));
const { CATEGORIES, LOG_FILE, applyMoves, categoryFor, dirOf, memoryFs, planMoves, runCli, scan, summarize } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Categories", () => {
  same(['holiday.JPG', 'notes.txt', 'song.mp3', 'backup.zip', 'data.csv', 'README', '.DS_Store'].map(categoryFor), ["images", "documents", "audio", "archives", "other", "other", null]);
});
test("Stage 1: Planning moves", () => {
  same(planMoves('inbox', ['a.png', '.env', 'b.pdf']), [{"from": "inbox/a.png", "to": "inbox/images/a.png"}, {"from": "inbox/b.pdf", "to": "inbox/documents/b.pdf"}]);
});
test("Stage 2: Scanning skips folders", async () => {
  same(await (await scan(memoryFs({ 'in/a.txt': '1', 'in/sub/b.txt': '2', 'in/c.png': '3' }), 'in')), ["a.txt", "c.png"]);
});
test("Stage 2: Moving never overwrites", async () => {
  same(await ((async () => { const fs = memoryFs({ 'in/a.txt': 'new', 'in/b.png': 'img', 'in/documents/a.txt': 'old' }); const r = await applyMoves(fs, planMoves('in', ['a.txt', 'b.png'])); return [r.moved.length, r.skipped, fs.snapshot()]; })()), [1, ["in/documents/a.txt"], {"in/a.txt": "new", "in/documents/a.txt": "old", "in/images/b.png": "img"}]);
});
test("Stage 3: Summaries", () => {
  same([summarize(planMoves('in', ['a.png', 'b.pdf', 'c.png'])), summarize([])], ["documents: 1, images: 2", ""]);
});
test("Stage 3: plan, apply and undo", async () => {
  same(await ((async () => { const fs = memoryFs({ 'in/a.png': '1', 'in/b.md': '2' }); const p = await runCli(['plan', 'in'], { fs }); const a = await runCli(['apply', 'in'], { fs }); const files = Object.keys(fs.snapshot()); const u = await runCli(['undo'], { fs }); return [p.output.at(-1), a.output[0], files, u.output[0], Object.keys(fs.snapshot())]; })()), ["Plan: 2 files (documents: 1, images: 1). Run apply to move them.", "Moved 2 files (documents: 1, images: 1).", ["in/documents/b.md", "in/images/a.png", "organize-log.json"], "Restored 2 files.", ["in/a.png", "in/b.md"]]);
});
test("Stage 3: Errors", async () => {
  same(await ((async () => { const fs = memoryFs({ 'empty/': '' }); return [await runCli(['plan', 'nope'], { fs }), (await runCli(['plan', 'empty'], { fs })).output[0], (await runCli(['undo'], { fs })).code]; })()), [{"output": ["Folder not found: nope"], "code": 1}, "Nothing to organize in empty.", 1]);
});
