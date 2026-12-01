// units.js · unit logic. Pure functions: no page access, so they can be tested.

// How many metres one of a length unit is. 0 means "not a length unit".
function metresPer(unit) {
  switch (unit) {
    case "mm": return 0.001;
    case "cm": return 0.01;
    case "m": return 1;
    case "km": return 1000;
    case "in": return 0.0254;
    case "ft": return 0.3048;
    case "mi": return 1609.344;
    default: return 0;
  }
}

// How many kilograms one of a weight unit is. 0 means "not a weight unit".
function kilogramsPer(unit) {
  switch (unit) {
    case "g": return 0.001;
    case "kg": return 1;
    case "oz": return 0.028349523125;
    case "lb": return 0.45359237;
    default: return 0;
  }
}

// What a unit measures.
function category(unit) {
  // TODO (stage 2): return "length" or "weight" using metresPer and kilogramsPer, or "" for unknown units
  return "";
}

// Converts value from one unit to another of the same category. NaN when that is impossible.
function convertUnits(value, from, to) {
  // TODO (stage 2): if the categories differ or are unknown return NaN; otherwise convert to the base unit and then to the target
  return NaN;
}

// Up to four decimals, without trailing zeros: 1.5 → "1.5", 1.60934 → "1.6093".
function formatNumber(n) {
  // TODO (stage 3): round to 4 decimals with toFixed, then turn it back into a number and a string so trailing zeros disappear
  return "";
}

// Reads text such as "5 km" or "12.5 lb". Returns { ok: true, value, unit } or { ok: false, error }.
function parseQuantity(text) {
  // TODO (stage 3): split the text at the first space with indexOf and slice; the number part must be a number and the unit known
  return { ok: false, error: "Not written yet." };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { metresPer, kilogramsPer, category, convertUnits, formatNumber, parseQuantity };
}
