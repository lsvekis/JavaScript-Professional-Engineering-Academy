// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
// The browser loads memory-fs.js first as a script; in Node its values become globals the same way.
Object.assign(globalThis, require(path.join(__dirname, "../solution/memory-fs.js")));
const lib = Object.assign({}, require(path.join(__dirname, "../solution/memory-fs.js")), require(path.join(__dirname, "../solution/contacts.js")));
const { createContactRepo, createContactService, createJsonDb, memoryFs, runCli, validateContact } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Valid contacts are cleaned", () => {
  same(validateContact({ name: '  Dana Lee ', email: 'DANA@Example.com ', phone: '+1 (555) 014-2' }), {"ok": true, "value": {"name": "Dana Lee", "email": "dana@example.com", "phone": "+1 (555) 014-2"}});
});
test("Stage 1: Every problem is reported", () => {
  same([validateContact({ name: 'A', email: 'nope', phone: '12' }).errors, validateContact({ name: 'Bo', email: 'bo@x.io' }).ok], [["Name must be 2–60 characters.", "Email must look like name@example.com.", "Phone must have 7–15 digits."], true]);
});
test("Stage 2: The JSON database", async () => {
  same(await ((async () => { const fs = memoryFs(); const db = createJsonDb(fs, 'c.json'); const empty = await db.read(); const r = await db.update((d) => ({ data: { ...d, nextId: 9 }, result: 'ok' })); let err = ''; try { await createJsonDb(memoryFs({ 'b.json': '{' }), 'b.json').read(); } catch (e) { err = e.message; } return [empty, r, JSON.parse(fs.snapshot()['c.json']).nextId, err]; })()), [{"contacts": [], "nextId": 1}, "ok", 9, "b.json is not valid JSON."]);
});
test("Stage 2: The repository", async () => {
  same(await ((async () => { const repo = createContactRepo(createJsonDb(memoryFs(), 'c.json')); await repo.insert({ name: 'Zoe', email: 'z@x.io' }); await repo.insert({ name: 'Ada', email: 'a@x.io' }); const all = (await repo.all()).map((c) => c.id + c.name); const found = await repo.findByEmail('A@X.io'); const hits = (await repo.search('ZO')).length; const gone = await repo.remove(1); return [all, found.name, hits, gone.name, await repo.remove(1)]; })()), [["2Ada", "1Zoe"], "Ada", 1, "Zoe", null]);
});
test("Stage 3: The service refuses duplicates", async () => {
  same(await ((async () => { const s = createContactService(createContactRepo(createJsonDb(memoryFs(), 'c.json'))); const a = await s.add({ name: 'Ada Park', email: 'ada@example.com' }); const b = await s.add({ name: 'Ada P', email: 'ADA@example.com' }); return [a.contact.id, b]; })()), [1, {"ok": false, "errors": ["A contact with that email already exists."]}]);
});
test("Stage 3: The command line", async () => {
  same(await ((async () => { const fs = memoryFs(); const run = async (a) => (await runCli(a, { fs })); const a = await run(['add', 'Dana Lee', 'DANA@example.com']); const l = await run(['list']); const r = await run(['remove', '7']); return [a.output, l.output, r]; })()), [["Added #1 Dana Lee <dana@example.com>"], ["#1 Dana Lee <dana@example.com>"], {"output": ["No contact #7"], "code": 1}]);
});
