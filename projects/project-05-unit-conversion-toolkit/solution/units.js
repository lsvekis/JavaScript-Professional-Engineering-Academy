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
  if (metresPer(unit) > 0) return "length";
  if (kilogramsPer(unit) > 0) return "weight";
  return "";
}

// Converts value from one unit to another of the same category. NaN when that is impossible.
function convertUnits(value, from, to) {
  const kind = category(from);
  if (kind === "" || kind !== category(to)) return NaN;
  if (kind === "length") return value * metresPer(from) / metresPer(to);
  return value * kilogramsPer(from) / kilogramsPer(to);
}

// Up to four decimals, without trailing zeros: 1.5 → "1.5", 1.60934 → "1.6093".
function formatNumber(n) {
  return String(Number(n.toFixed(4)));
}

// Reads text such as "5 km" or "12.5 lb". Returns { ok: true, value, unit } or { ok: false, error }.
function parseQuantity(text) {
  const clean = text.trim();
  const space = clean.indexOf(" ");
  if (space === -1) return { ok: false, error: "Type a number, a space and a unit, for example 5 km." };
  const value = Number(clean.slice(0, space));
  const unit = clean.slice(space + 1).trim().toLowerCase();
  if (!Number.isFinite(value)) return { ok: false, error: "The first part must be a number." };
  if (category(unit) === "") return { ok: false, error: "Unknown unit: " + unit };
  return { ok: true, value, unit };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { metresPer, kilogramsPer, category, convertUnits, formatNumber, parseQuantity };
}
