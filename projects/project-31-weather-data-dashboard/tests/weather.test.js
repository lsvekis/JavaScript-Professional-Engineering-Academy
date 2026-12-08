// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
// The browser loads practice-api.js first as a script; in Node its values become globals the same way.
Object.assign(globalThis, require(path.join(__dirname, "../solution/practice-api.js")));
const lib = Object.assign({}, require(path.join(__dirname, "../solution/practice-api.js")), require(path.join(__dirname, "../solution/weather.js")));
const { API_BASE, PRACTICE_DATA, addCity, apiFetch, comfortLabel, formatReading, getMany, getWeather, offlineFetch, summarize, weatherUrl } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Request URLs", () => {
  same([weatherUrl('Lisbon', 'c'), weatherUrl(' New York ', 'f')], ["https://api.example.com/weather?city=Lisbon&units=c", "https://api.example.com/weather?city=New+York&units=f"]);
});
test("Stage 1: Formatting a reading", () => {
  same(formatReading({ city: 'Lisbon', temp: 19, units: 'C', condition: 'Sunny' }), "Lisbon: 19 °C, Sunny");
});
test("Stage 2: Fetching one city", async () => {
  same(await (await getWeather('oslo', 'f')), {"city": "Oslo", "tempC": -3, "condition": "Snow", "units": "F", "temp": 27});
});
test("Stage 2: Errors carry the API's message", async () => {
  same(await ([await getWeather('Paris', 'c').catch((e) => e.message), await getWeather('  ', 'c').catch((e) => e.message)]), ["No weather for Paris", "Enter a city."]);
});
test("Stage 2: One failure does not hide the others", async () => {
  same(await ((await getMany(['Toronto', 'Paris'], 'c')).map((r) => r.ok ? formatReading(r.reading) : r.city + ' failed: ' + r.error)), ["Toronto: 4 °C, Cloudy", "Paris failed: No weather for Paris"]);
});
test("Stage 3: Comfort labels", () => {
  same([-3, 4, 19, 25, 31].map(comfortLabel), ["Freezing", "Cold", "Mild", "Warm", "Hot"]);
});
test("Stage 3: Summary", () => {
  same((() => { const s = summarize([{ ok: true, reading: { city: 'Oslo', tempC: -3 } }, { ok: false }, { ok: true, reading: { city: 'Lisbon', tempC: 19 } }]); return [s.loaded, s.failed, s.warmest.city, summarize([]).warmest]; })(), [2, 1, "Lisbon", null]);
});
test("Stage 2: Adding cities", () => {
  same([addCity(['Oslo'], ' Lisbon ').cities, addCity(['Oslo'], 'oslo').error, addCity([], ' ').error], [["Oslo", "Lisbon"], "That city is already on the dashboard.", "Enter a city."]);
});
