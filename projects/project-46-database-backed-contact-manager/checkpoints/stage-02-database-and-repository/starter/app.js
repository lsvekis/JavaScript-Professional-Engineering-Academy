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
// The in-memory disk starts with two fictional contacts.
const disk = memoryFs({ "contacts.json": JSON.stringify({ contacts: [{ id: 1, name: "Ada Park", email: "ada@example.com", phone: "+1 555 0100" }, { id: 2, name: "Ben Ito", email: "ben@example.com", phone: "" }], nextId: 3 }, null, 2) + "\n" });
const execute = (args) => runCli(args, { fs: disk });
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
