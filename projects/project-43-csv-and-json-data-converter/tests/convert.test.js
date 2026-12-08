// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
// The browser loads memory-fs.js first as a script; in Node its values become globals the same way.
Object.assign(globalThis, require(path.join(__dirname, "../solution/memory-fs.js")));
const lib = Object.assign({}, require(path.join(__dirname, "../solution/memory-fs.js")), require(path.join(__dirname, "../solution/convert.js")));
const { columnTypes, inferValue, memoryFs, parseCsv, runCli, toCsv, typeRecords } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Quotes, commas and line breaks", () => {
  same(parseCsv('name,note\r\n"Lee, Ana","Say ""hi"""\r\nBo,"two\nlines"\r\n\r\n').records, [{"name": "Lee, Ana", "note": "Say \"hi\""}, {"name": "Bo", "note": "two\nlines"}]);
});
test("Stage 1: Rows of the wrong length", () => {
  same((() => { try { parseCsv('a,b,c\n1,2,3\n4,5'); } catch (e) { return e.message; } })(), "Row 3 has 2 values but the header has 3.");
});
test("Stage 1: Writing CSV", () => {
  same(toCsv([{ name: 'Lee, Ana', age: 34 }, { name: 'Bo "B"', note: null }]), "name,age,note\n\"Lee, Ana\",34,\n\"Bo \"\"B\"\"\",,\n");
});
test("Stage 2: Type inference", () => {
  same(['', 'true', 'false', '42', '-3.5', '007', '1e3', '12a', 'TRUE'].map(inferValue), [null, true, false, 42, -3.5, "007", "1e3", "12a", "TRUE"]);
});
test("Stage 2: Column types", () => {
  same((() => { const { headers, records } = parseCsv('a,b,c,d\n1,x,,true\n2,3,,false'); return columnTypes(headers, typeRecords(records)); })(), {"a": "number", "b": "mixed", "c": "empty", "d": "boolean"});
});
test("Stage 3: CSV to JSON and back", async () => {
  same(await ((async () => { const fs = memoryFs({ 'p.csv': 'name,age\n"Lee, Ana",34\n' }); const a = await runCli(['convert', 'p.csv', 'p.json'], { fs }); const b = await runCli(['convert', 'p.json', 'q.csv'], { fs }); return [a.output[0], fs.snapshot()['p.json'], b.output[0], fs.snapshot()['q.csv']]; })()), ["Converted 1 row: p.csv → p.json", "[{\"name\":\"Lee, Ana\",\"age\":34}]\n", "Converted 1 row: p.json → q.csv", "name,age\n\"Lee, Ana\",34\n"]);
});
test("Stage 3: Clear failures", async () => {
  same(await ((async () => { const fs = memoryFs({ 'x.json': '{"a":1}', 'bad.csv': 'a,b\n1' }); const o = async (args) => (await runCli(args, { fs })).output[0]; return [await o(['convert', 'nope.csv', 'a.json']), await o(['convert', 'x.json', 'y.txt']), await o(['convert', 'x.json', 'y.csv']), await o(['convert', 'bad.csv', 'b.json'])]; })()), ["File not found: nope.csv", "Convert .csv to .json or .json to .csv.", "x.json must contain an array of objects.", "bad.csv: Row 2 has 1 values but the header has 2."]);
});
