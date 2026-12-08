// app.js · the browser terminal (provided).

// app.js · the browser terminal (provided). It runs the same runCli as cli.js, with memory-fs instead of the disk.
const $ = (id) => document.querySelector("#" + id);
let ready = Promise.resolve();
// Splits a command line into words; "double quotes" keep spaces together.
function splitArgs(line) {
  const out = [];
  const re = /"([^"]*)"|(\S+)/g;
  let m;
  while ((m = re.exec(line))) out.push(m[1] ?? m[2]);
  return out;
}
// Prints one or more lines to the terminal.
function print(lines, cls) {
  for (const line of [].concat(lines)) {
    const div = document.createElement("div");
    div.textContent = line;
    if (cls) div.className = cls;
    $("screen").append(div);
  }
  $("screen").scrollTop = $("screen").scrollHeight;
}
// Shows every file in the in-memory disk.
function showFiles() {
  const snap = disk.snapshot();
  $("files").textContent = Object.keys(snap).length ? Object.entries(snap).map(([name, text]) => "── " + name + "\n" + text.trimEnd()).join("\n\n") : "(no files)";
}
// Runs one command line.
async function runLine(line) {
  print("$ node cli.js " + line, "cmd");
  try {
    const r = await execute(splitArgs(line));
    print(r.output, r.code ? "err" : "");
  } catch (e) {
    print("Error: " + e.message, "err");
  }
  showFiles();
}
// The in-memory disk holds fictional sales data. REPORT_TITLE plays the part of an environment variable.
const disk = memoryFs({ "sales.json": JSON.stringify([{"date": "2026-02-10", "region": "North", "product": "Desk lamp", "units": 3, "price": 24.99}, {"date": "2026-02-18", "region": "South", "product": "Notebook", "units": 10, "price": 4.5}, {"date": "2026-03-02", "region": "North", "product": "Desk lamp", "units": 4, "price": 24.99}, {"date": "2026-03-05", "region": "South", "product": "Notebook", "units": 20, "price": 4.5}, {"date": "2026-03-09", "region": "North", "product": "Gel pens", "units": 12, "price": 3.25}, {"date": "2026-03-15", "region": "West", "product": "Plant pot", "units": 5, "price": 15}, {"date": "2026-03-21", "region": "South", "product": "Desk lamp", "units": 2, "price": 24.99}, {"date": "2026-03-28", "region": "West", "product": "Notebook", "units": 6, "price": 4.5}], null, 2) + "\n" });
const env = { REPORT_TITLE: "Northwind Stationery sales" };
const execute = (args) => runCli(args, { fs: disk, env });
$("prompt").addEventListener("submit", (event) => {
  event.preventDefault();
  const line = $("cmd").value.trim();
  $("cmd").value = "";
  if (line) ready = runLine(line);
});
document.querySelector(".examples").addEventListener("click", (event) => {
  const b = event.target.closest("[data-run]");
  if (b) ready = runLine(b.dataset.run);
});
print("Type help, or press one of the example commands.", "muted");
showFiles();
