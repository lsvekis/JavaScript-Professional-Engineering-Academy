// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/convert.js")));
const { celsiusToFahrenheit, celsiusToKelvin, conversionTable, convert, describeTemperature, fahrenheitToCelsius, kelvinToCelsius, parseTemperature, roundTo, unitSymbol } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: 100 °C is 212 °F", () => {
  same(celsiusToFahrenheit(100), 212);
});
test("Stage 1: 32 °F is 0 °C", () => {
  same(fahrenheitToCelsius(32), 0);
});
test("Stage 1: 0 °C is 273.15 K", () => {
  same(celsiusToKelvin(0), 273.15);
});
test("Stage 1: 0 K is −273.15 °C", () => {
  same(kelvinToCelsius(0), -273.15);
});
test("Stage 1: −40 is the same in °C and °F", () => {
  same(celsiusToFahrenheit(-40), -40);
});
test("Stage 2: convert(100, 'C', 'F') is 212", () => {
  same(convert(100, 'C', 'F'), 212);
});
test("Stage 2: convert(98.6, 'F', 'C') is 37", () => {
  same(convert(98.6, 'F', 'C'), 37);
});
test("Stage 2: convert(300, 'K', 'F') rounds to 2 places", () => {
  same(convert(300, 'K', 'F'), 80.33);
});
test("Stage 2: Converting to the same unit changes nothing", () => {
  same(convert(12.5, 'C', 'C'), 12.5);
});
test("Stage 2: Unit symbols", () => {
  same([unitSymbol('C'), unitSymbol('F'), unitSymbol('K')], ["°C", "°F", "K"]);
});
test("Stage 2: Descriptions at the boundaries", () => {
  same([0, 9.9, 10, 19, 20, 30].map(describeTemperature), ["Freezing", "Cold", "Mild", "Mild", "Warm", "Hot"]);
});
test("Stage 3: Valid text becomes a number", () => {
  same(parseTemperature('21.5', 'C'), {"ok": true, "value": 21.5});
});
test("Stage 3: Text that is not a number is rejected", () => {
  same(parseTemperature('warm', 'C'), {"ok": false, "error": "Enter a number."});
});
test("Stage 3: Empty text is rejected", () => {
  same(parseTemperature('  ', 'F').ok, false);
});
test("Stage 3: Below absolute zero is rejected in every unit", () => {
  same([parseTemperature('-300', 'C').error, parseTemperature('-1', 'K').ok, parseTemperature('-459.67', 'F').ok], ["That is below absolute zero.", false, true]);
});
test("Stage 3: Table from 0 to 20 in steps of 10", () => {
  same(conversionTable(0, 20, 10), "0 °C = 32 °F\n10 °C = 50 °F\n20 °C = 68 °F");
});
test("Stage 3: A step of 0 gives an empty table (no endless loop)", () => {
  same(conversionTable(0, 10, 0), "");
});
