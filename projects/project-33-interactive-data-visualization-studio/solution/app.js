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
  const chart = $("chart");
  chart.replaceChildren();
  chart.setAttribute("aria-label", rows.length ? ($("type").value === "line" ? "Line" : "Bar") + " chart: " + rows.map((r) => r.label + " " + r.value).join(", ") : "Empty chart");
  if (rows.length === 0) return renderSummary(rows);
  const bars = barLayout(rows, PLOT.width, PLOT.height);
  if ($("type").value === "line") {
    chart.append(svgEl("polyline", { points: linePoints(rows, PLOT.width, PLOT.height) }));
  } else {
    for (const b of bars) {
      const rect = svgEl("rect", { x: b.x, y: b.y, width: b.w, height: b.h });
      const title = svgEl("title", {});
      title.textContent = b.label + ": " + b.value;
      rect.append(title);
      chart.append(rect);
    }
  }
  for (const b of bars) {
    const t = svgEl("text", { x: b.x + b.w / 2, y: PLOT.height + 15, "text-anchor": "middle" });
    t.textContent = b.label;
    chart.append(t);
  }
  const axis = svgEl("text", { x: 4, y: 12, class: "axis" });
  axis.textContent = "max " + niceMax(Math.max(0, ...rows.map((r) => r.value)));
  chart.append(axis);
  renderSummary(rows);
}

// Draws the summary line.
function renderSummary(rows) {
  const s = summarize(rows);
  $("summary").textContent = s ? "Total " + s.total + " · average " + s.average + " · highest " + s.highest : "No data yet.";
}

$("data").value = SAMPLE_TEXT;
$("data").addEventListener("input", update);
$("type").addEventListener("change", update);
update();
