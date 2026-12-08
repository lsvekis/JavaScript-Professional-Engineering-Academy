// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
// The browser loads practice-api.js first as a script; in Node its values become globals the same way.
Object.assign(globalThis, require(path.join(__dirname, "../solution/practice-api.js")));
const lib = Object.assign({}, require(path.join(__dirname, "../solution/practice-api.js")), require(path.join(__dirname, "../solution/sources.js")));
const { API_BASE, PRACTICE_DATA, SOURCES, apiFetch, fetchJson, healthLine, loadAll, offlineFetch, toWidget, updatedLabel, withOutage } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Weather and stock widgets", () => {
  same([toWidget('weather', { city: 'Toronto', temp: 4, units: 'C', condition: 'Cloudy' }), toWidget('stock', [{ name: 'Gel pens', price: 3.25 }, { name: 'Notebook', price: 4.5 }])], [{"headline": "4 °C", "detail": "Toronto, Cloudy"}, {"headline": "2 in stock", "detail": "Cheapest: Gel pens ($3.25)"}]);
});
test("Stage 1: Team and tasks widgets", () => {
  same([toWidget('team', [{ role: 'admin' }, { role: 'viewer' }, { role: 'viewer' }]).detail, toWidget('tasks', [{ done: true }, { done: false }, { done: false }])], ["1 admin, 2 viewer", {"headline": "2 open", "detail": "1 of 3 done"}]);
});
test("Stage 2: fetchJson reads JSON and reports HTTP errors", async () => {
  same(await ([(await fetchJson(API_BASE + '/users')).length, await fetchJson(API_BASE + '/status/503').catch((e) => e.message)]), [3, "HTTP 503"]);
});
test("Stage 2: fetchJson gives up after the timeout", async () => {
  same(await (await fetchJson(API_BASE + '/slow?ms=1500', { timeoutMs: 50 }).catch((e) => e.message)), "Timed out after 50 ms");
});
test("Stage 2: loadAll keeps going when one source fails", async () => {
  same(await ((await loadAll([SOURCES[0], { id: 'tasks', title: 'Tasks', path: '/status/503' }])).map((r) => r.state + ':' + (r.headline || r.message))), ["ok:4 °C", "error:HTTP 503"]);
});
test("Stage 3: Outage switch", () => {
  same([withOutage(SOURCES, 'team')[2].path, withOutage(SOURCES, 'team')[0].path, SOURCES[2].path, withOutage(SOURCES, '').every((s, i) => s.path === SOURCES[i].path)], ["/status/503", "/weather?city=Toronto", "/users", true]);
});
test("Stage 3: Health line and time", () => {
  same([healthLine([{ state: 'ok' }, { state: 'ok' }]), healthLine([{ state: 'ok' }, { state: 'error', title: 'Tasks' }]), updatedLabel(new Date(Date.UTC(2026, 2, 10, 9, 5, 3)))], ["2 of 2 sources up", "1 of 2 sources up · down: Tasks", "Updated 09:05:03 UTC"]);
});
