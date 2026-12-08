// chart.js · chart maths. Parses the data, computes a nice scale and the position of every bar and point. No page code.

// Fictional data: visitors per day (hundreds).
const SAMPLE_TEXT = "Mon,12\nTue,18\nWed,9\nThu,20\nFri,15";
// Rounds to one decimal place so positions are easy to read and test.
const r1 = (n) => Math.round(n * 10) / 10;

// Parses "label,value" lines. Returns { rows, errors }.
function parseData(text) {
  const rows = [];
  const errors = [];
  text.split("\n").forEach((line, i) => {
    if (line.trim() === "") return;
    const comma = line.indexOf(",");
    const label = (comma < 0 ? line : line.slice(0, comma)).trim();
    const raw = comma < 0 ? "" : line.slice(comma + 1).trim();
    const value = Number(raw);
    if (label === "") errors.push("Line " + (i + 1) + ": label is missing");
    else if (raw === "" || !Number.isFinite(value)) errors.push("Line " + (i + 1) + ": value must be a number");
    else rows.push({ label, value });
  });
  return { rows, errors };
}

// A "nice" axis maximum: 37 → 50, 20 → 20, 120 → 200.
function niceMax(max) {
  if (max <= 0) return 1;
  const power = 10 ** Math.floor(Math.log10(max));
  for (const step of [1, 2, 5, 10]) {
    if (step * power >= max) return step * power;
  }
  return 10 * power;
}

// Bar positions inside a width × height area, scaled to niceMax of the largest value.
function barLayout(rows, width, height) {
  // TODO (stage 2): slot = width / rows.length, gap = 20% of the slot; for each row x = i*slot + gap/2, w = slot - gap, h = value / top * height, y = height - h (all rounded with r1)
  return [];
}

// The polyline points for a line chart.
function linePoints(rows, width, height) {
  // TODO (stage 3): points at the centre of each slot: x = i*slot + slot/2, y = height - value/top*height; return 'x,y x,y …'
  return "";
}

// Totals for the summary line.
function summarize(rows) {
  // TODO (stage 3): { total, average (r1), highest: label of the largest value } or null when there are no rows
  return null;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { SAMPLE_TEXT, r1, parseData, niceMax, barLayout, linePoints, summarize };
}
