// convert.js · temperature logic. Pure functions: no page access, so they can be tested.

// Rounds a number to a number of decimal places. Provided.
function roundTo(value, places) {
  const factor = 10 ** places;
  return Math.round(value * factor) / factor;
}

// Celsius → Fahrenheit.
function celsiusToFahrenheit(c) {
  return c * 9 / 5 + 32;
}

// Fahrenheit → Celsius.
function fahrenheitToCelsius(f) {
  return (f - 32) * 5 / 9;
}

// Celsius → Kelvin.
function celsiusToKelvin(c) {
  return c + 273.15;
}

// Kelvin → Celsius.
function kelvinToCelsius(k) {
  return k - 273.15;
}

// Converts value from one unit ("C", "F" or "K") to another, rounded to two decimals.
function convert(value, from, to) {
  let celsius;
  switch (from) {
    case "C": celsius = value; break;
    case "F": celsius = fahrenheitToCelsius(value); break;
    case "K": celsius = kelvinToCelsius(value); break;
    default: return NaN;
  }
  let result;
  if (to === "C") result = celsius;
  else if (to === "F") result = celsiusToFahrenheit(celsius);
  else if (to === "K") result = celsiusToKelvin(celsius);
  else return NaN;
  return roundTo(result, 2);
}

// The symbol shown after a value.
function unitSymbol(unit) {
  if (unit === "K") return "K";
  return "°" + unit;
}

// Describes a Celsius temperature in words.
function describeTemperature(celsius) {
  if (celsius <= 0) return "Freezing";
  if (celsius < 10) return "Cold";
  if (celsius < 20) return "Mild";
  if (celsius < 30) return "Warm";
  return "Hot";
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
