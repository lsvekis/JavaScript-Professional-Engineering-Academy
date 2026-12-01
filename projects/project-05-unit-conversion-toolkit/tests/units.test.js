// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/units.js")));
const { category, convertUnits, formatNumber, kilogramsPer, metresPer, parseQuantity } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Metric length factors", () => {
  same([metresPer('mm'), metresPer('cm'), metresPer('m'), metresPer('km')], [0.001, 0.01, 1, 1000]);
});
test("Stage 1: Imperial length factors", () => {
  same([metresPer('in'), metresPer('ft'), metresPer('mi')], [0.0254, 0.3048, 1609.344]);
});
test("Stage 1: Weight factors", () => {
  same([kilogramsPer('g'), kilogramsPer('kg'), kilogramsPer('lb')], [0.001, 1, 0.45359237]);
});
test("Stage 1: Unknown units are 0", () => {
  same([metresPer('kg'), kilogramsPer('km'), metresPer('')], [0, 0, 0]);
});
test("Stage 2: Categories", () => {
  same([category('ft'), category('oz'), category('litre')], ["length", "weight", ""]);
});
test("Stage 2: 1 mile in km", () => {
  same(Math.round(convertUnits(1, 'mi', 'km') * 10000) / 10000, 1.6093);
});
test("Stage 2: 3 ft in cm", () => {
  same(Math.round(convertUnits(3, 'ft', 'cm') * 100) / 100, 91.44);
});
test("Stage 2: 2.2 lb in kg", () => {
  same(Math.round(convertUnits(2.2, 'lb', 'kg') * 1000) / 1000, 0.998);
});
test("Stage 2: Length to weight is impossible", () => {
  same(Number.isNaN(convertUnits(1, 'kg', 'km')), true);
});
test("Stage 2: Unknown units are impossible", () => {
  same(Number.isNaN(convertUnits(1, 'm', 'parsec')), true);
});
test("Stage 3: Formatting removes trailing zeros", () => {
  same([formatNumber(1.5), formatNumber(1.609344), formatNumber(2), formatNumber(0.00001)], ["1.5", "1.6093", "2", "0"]);
});
test("Stage 3: Parsing '5 km'", () => {
  same(parseQuantity('5 km'), {"ok": true, "value": 5, "unit": "km"});
});
test("Stage 3: Parsing ignores extra spaces and capitals", () => {
  same(parseQuantity('  12.5   LB '), {"ok": true, "value": 12.5, "unit": "lb"});
});
test("Stage 3: Parsing errors", () => {
  same([parseQuantity('5km').ok, parseQuantity('five km').error, parseQuantity('5 parsecs').error], [false, "The first part must be a number.", "Unknown unit: parsecs"]);
});
