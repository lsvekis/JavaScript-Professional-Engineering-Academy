// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/components.js")));
const { DisclosureGroup, Emitter, TabsModel } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: on, emit and unsubscribe", () => {
  same((() => { const e = new Emitter(); const seen = []; const off = e.on('x', (d) => seen.push(d)); e.on('x', (d) => seen.push(d * 10)); const n = e.emit('x', 1); off(); e.emit('x', 2); return [n, seen, e.emit('nothing')]; })(), [2, [1, 10, 20], 0]);
});
test("Stage 2: Tabs wrap around and announce changes", () => {
  same((() => { const t = new TabsModel(3); const events = []; t.on('change', (d) => events.push(d.previous + '>' + d.index)); t.prev(); t.next(); const same = t.select(0); t.last(); return [t.index, events, same]; })(), [2, ["0>2", "2>0", "0>2"], false]);
});
test("Stage 2: State is private and validated", () => {
  same((() => { const t = new TabsModel(3, 9); let err = ''; try { new TabsModel(0); } catch (e) { err = e.name; } return [Object.keys(t), t.index, t.count, err]; })(), [[], 2, 3, "RangeError"]);
});
test("Stage 3: Single mode closes the others", () => {
  same((() => { const g = new DisclosureGroup(3); const events = []; g.on('toggle', (d) => events.push(d.index + (d.open ? '+' : '-'))); g.toggle(0); g.toggle(2); g.toggle(2); return [g.openItems, events]; })(), [[], ["0+", "0-", "2+", "2-"]]);
});
test("Stage 3: Multiple mode keeps several open", () => {
  same((() => { const g = new DisclosureGroup(3, { multiple: true }); g.toggle(2); g.toggle(0); let err = ''; try { g.toggle(5); } catch (e) { err = e.message; } return [g.openItems, g.isOpen(1), err]; })(), [[0, 2], false, "No panel 5"]);
});
