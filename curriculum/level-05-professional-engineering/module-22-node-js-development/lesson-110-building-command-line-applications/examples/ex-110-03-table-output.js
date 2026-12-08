const rows = [{ file: "index.html", kb: 12.4 }, { file: "app.js", kb: 148.25 }, { file: "logo.svg", kb: 3 }];
function render(rows, json) {
  if (json) return JSON.stringify(rows);
  const w = Math.max(...rows.map((r) => r.file.length));
  return rows.map((r) => r.file.padEnd(w) + "  " + r.kb.toFixed(1).padStart(6) + " KB").join("\n");
}
console.log(render(rows, false));
console.log(render(rows, true));
