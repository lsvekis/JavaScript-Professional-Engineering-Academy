// convert.js · temperature logic. Pure functions: no page access, so they can be tested.

// Rounds a number to a number of decimal places. Provided.
function roundTo(value, places) {
  const factor = 10 ** places;
  return Math.round(value * factor) / factor;
}

// Celsius → Fahrenheit.
function celsiusToFahrenheit(c) {
  // TODO (stage 1): return the temperature in Fahrenheit: c × 9 / 5 + 32
}

// Fahrenheit → Celsius.
function fahrenheitToCelsius(f) {
  // TODO (stage 1): return the temperature in Celsius: (f − 32) × 5 / 9
}

// Celsius → Kelvin.
function celsiusToKelvin(c) {
  // TODO (stage 1): return c + 273.15
}

// Kelvin → Celsius.
function kelvinToCelsius(k) {
  // TODO (stage 1): return k − 273.15
}

// Converts value from one unit ("C", "F" or "K") to another, rounded to two decimals.
function convert(value, from, to) {
  // TODO (stage 2): convert any unit to Celsius first, then from Celsius to the target unit; round to 2 places
  return NaN;
}

// The symbol shown after a value.
function unitSymbol(unit) {
  // TODO (stage 2): return "°C", "°F" or "K" for the unit letter
  return "";
}

// Describes a Celsius temperature in words.
function describeTemperature(celsius) {
  // TODO (stage 2): return Freezing (0 or below), Cold (below 10), Mild (below 20), Warm (below 30) or Hot
  return "";
}

// Checks the text typed for a temperature in a unit.
// Returns { ok: true, value } or { ok: false, error }.
function parseTemperature(text, unit) {
  // TODO (stage 3): convert the text to a number; reject empty text, non-numbers and values below absolute zero
  return { ok: true, value: Number(text) };
}

// A Celsius → Fahrenheit table from start to end (inclusive) in steps, one line per value.
function conversionTable(start, end, step) {
  // TODO (stage 3): build one line per step: "0 °C = 32 °F", joined with "\n"; return "" if step is not positive
  return "";
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { roundTo, celsiusToFahrenheit, fahrenheitToCelsius, celsiusToKelvin, kelvinToCelsius, convert, unitSymbol, describeTemperature, parseTemperature, conversionTable };
}
