// app.js · draws the SVG chart from the layout and handles the editor. You write this file.

const SVG = "http://www.w3.org/2000/svg";
const $ = (id) => document.querySelector("#" + id);
const PLOT = { width: 300, height: 200 };
// Creates an SVG element with attributes.
function svgEl(name, attrs) {
  const el = document.createElementNS(SVG, name);
  for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
  return el;
}

// Reads the editor and redraws.
function update() {
  const { rows, errors } = parseData($("data").value);
  $("errors").replaceChildren(...errors.map((e) => Object.assign(document.createElement("li"), { textContent: e })));
  drawChart(rows);
}

// Draws the chart for these rows.
function drawChart(rows) {
  // TODO (stage 2): clear the SVG; set its aria-label; draw a <rect> with a <title> per bar (or one <polyline> for line charts); add an axis label text 'max <top>' and each row's label under its slot
}

// Draws the summary line.
function renderSummary(rows) {
  // TODO (stage 3): #summary: 'Total 74 · average 14.8 · highest Thu' or 'No data yet.'
}

$("data").value = SAMPLE_TEXT;
$("data").addEventListener("input", update);
$("type").addEventListener("change", update);
update();
