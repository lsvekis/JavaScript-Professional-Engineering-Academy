// chart.js · chart maths. Parses the data, computes a nice scale and the position of every bar and point. No page code.

// Fictional data: visitors per day (hundreds).
const SAMPLE_TEXT = "Mon,12\nTue,18\nWed,9\nThu,20\nFri,15";
// Rounds to one decimal place so positions are easy to read and test.
const r1 = (n) => Math.round(n * 10) / 10;

// Parses "label,value" lines. Returns { rows, errors }.
function parseData(text) {
  // TODO (stage 1): split into lines; skip blank ones; split on the first comma; collect { label, value } rows and 'Line n: …' errors
  return { rows: [], errors: [] };
}

// A "nice" axis maximum: 37 → 50, 20 → 20, 120 → 200.
function niceMax(max) {
  // TODO (stage 1): the smallest of 1, 2, 5 × 10^k that is >= max (1 when max <= 0)
  return 1;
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
