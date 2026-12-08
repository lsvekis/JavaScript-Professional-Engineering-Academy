"""Level 5 projects 41–45: Node.js command-line tools and a REST API. The logic file is plain CommonJS that
runs in Node.js (cli.js, provided) and in the website's browser terminal (app.js, provided), with the file
system passed in: node:fs/promises in Node, an in-memory stand-in (memory-fs.js) in the browser and the tests."""
from project_kit import sec, prompts

SCOPE5 = "Level 5 is professional Node.js work, so the logic file is the project: plain CommonJS with no page code. `cli.js` (provided) runs it in Node.js with the real file system: `node cli.js help`. On the website, `app.js` (provided) is a browser terminal that runs the same commands against `memory-fs.js`, an in-memory stand-in for `node:fs/promises`. Passing the file system in (dependency injection) is what makes the tool testable."

MEMORY_FS = r'''
// memory-fs.js · an in-memory stand-in for node:fs/promises (provided).
// The browser terminal and the tests use it; cli.js passes the real require("node:fs/promises") instead.
const memoryFs = (initial = {}) => {
  const files = new Map();
  const dirs = new Set([""]);
  const norm = (p) => String(p).split("/").filter((s) => s && s !== ".").join("/");
  const parent = (k) => (k.includes("/") ? k.slice(0, k.lastIndexOf("/")) : "");
  const addDirs = (k) => {
    for (let d = parent(k); d; d = parent(d)) dirs.add(d);
  };
  const fail = (code, op, p) => {
    const text = { ENOENT: "no such file or directory", EEXIST: "file already exists", ENOTDIR: "not a directory" }[code];
    return Object.assign(new Error(code + ": " + text + ", " + op + " '" + p + "'"), { code });
  };
  for (const [p, text] of Object.entries(initial)) {
    const k = norm(p);
    if (p.endsWith("/")) dirs.add(k);
    else files.set(k, String(text));
    addDirs(k);
  }
  const later = async (fn) => fn();
  return {
    readFile: (p) => later(() => {
      if (!files.has(norm(p))) throw fail("ENOENT", "open", p);
      return files.get(norm(p));
    }),
    writeFile: (p, data) => later(() => {
      if (!dirs.has(parent(norm(p)))) throw fail("ENOENT", "open", p);
      files.set(norm(p), String(data));
    }),
    readdir: (p, opts = {}) => later(() => {
      const k = norm(p);
      if (!dirs.has(k)) throw fail(files.has(k) ? "ENOTDIR" : "ENOENT", "scandir", p);
      const pre = k ? k + "/" : "";
      const kids = new Map();
      for (const f of files.keys()) if (f.startsWith(pre) && !f.slice(pre.length).includes("/")) kids.set(f.slice(pre.length), "file");
      for (const d of dirs) if (d && d.startsWith(pre) && !d.slice(pre.length).includes("/")) kids.set(d.slice(pre.length), "dir");
      const names = [...kids.keys()].sort();
      return opts.withFileTypes ? names.map((name) => ({ name, isFile: () => kids.get(name) === "file", isDirectory: () => kids.get(name) === "dir" })) : names;
    }),
    mkdir: (p, opts = {}) => later(() => {
      const k = norm(p);
      if (dirs.has(k)) {
        if (opts.recursive) return;
        throw fail("EEXIST", "mkdir", p);
      }
      if (!dirs.has(parent(k)) && !opts.recursive) throw fail("ENOENT", "mkdir", p);
      dirs.add(k);
      addDirs(k);
    }),
    rename: (a, b) => later(() => {
      if (!files.has(norm(a))) throw fail("ENOENT", "rename", a);
      if (!dirs.has(parent(norm(b)))) throw fail("ENOENT", "rename", b);
      files.set(norm(b), files.get(norm(a)));
      files.delete(norm(a));
    }),
    unlink: (p) => later(() => {
      if (!files.delete(norm(p))) throw fail("ENOENT", "unlink", p);
    }),
    stat: (p) => later(() => {
      const k = norm(p);
      if (files.has(k)) return { size: files.get(k).length, isFile: () => true, isDirectory: () => false };
      if (dirs.has(k)) return { size: 0, isFile: () => false, isDirectory: () => true };
      throw fail("ENOENT", "stat", p);
    }),
    // Not part of node:fs: every file and its text, for the terminal's file panel and for tests.
    snapshot: () => Object.fromEntries([...files].sort(([a], [b]) => a.localeCompare(b))),
  };
};
'''

TERM_CSS = ".app.wide { max-width: 900px; }\n.terminal { background: #0f1420; color: #d7e0f0; font: 13px/1.5 ui-monospace, Menlo, Consolas, monospace; padding: 10px 12px; border-radius: 10px; min-height: 220px; max-height: 360px; overflow: auto; white-space: pre-wrap; margin: 8px 0; }\n.terminal .cmd { color: #8fb4ff; }\n.terminal .err { color: #ff9b91; }\n.terminal .muted { color: #8a93a6; }\n.prompt { font-family: ui-monospace, monospace; align-self: center; }\n#cmd { flex: 1; font-family: ui-monospace, monospace; }\n.examples { display: flex; flex-wrap: wrap; gap: 6px; }\n.examples button { font: 12px ui-monospace, monospace; background: #e7ebf3; color: #1b1f2a; padding: 4px 8px; }\n#files { background: #f4f6fa; padding: 10px; border-radius: 8px; max-height: 260px; overflow: auto; font-size: 12px; }"

def term_html(title, intro, examples, files_title="Files"):
    ex = "\n".join("    <button type=\"button\" data-run='%s'>%s</button>" % (e.replace("'", "&#39;"), e.replace("&", "&amp;").replace("<", "&lt;")) for e in examples)
    return '''
<main class="app wide">
  <h1>%s</h1>
  <p class="small muted">%s This page is a browser terminal for the Node.js tool; the downloaded project runs the same commands with <code>node cli.js …</code>.</p>
  <div class="examples" aria-label="Example commands">
%s
  </div>
  <pre id="screen" class="terminal" aria-live="polite" tabindex="0"></pre>
  <form id="prompt" class="row" novalidate>
    <label for="cmd" class="prompt">$ node cli.js</label>
    <input id="cmd" autocomplete="off" spellcheck="false">
    <button type="submit">Run</button>
  </form>
  <h2>%s</h2>
  <pre id="files" aria-live="polite"></pre>
</main>
''' % (title, intro, ex, files_title)

def term_app(setup):
    """All of app.js for a terminal project (provided). setup must define `disk` and `async function execute(args)` returning { output, code }."""
    return [sec(0, "", '''
// app.js · the browser terminal (provided). It runs the same runCli as cli.js, with memory-fs instead of the disk.
const $ = (id) => document.querySelector("#" + id);
let ready = Promise.resolve();
// Splits a command line into words; "double quotes" keep spaces together.
function splitArgs(line) {
  const out = [];
  const re = /"([^"]*)"|(\\S+)/g;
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
  $("files").textContent = Object.keys(snap).length ? Object.entries(snap).map(([name, text]) => "── " + name + "\\n" + text.trimEnd()).join("\\n\\n") : "(no files)";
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
''' + setup.strip("\n") + '''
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
''')]

def run_ui(line):
    """JS for a page test: run a command in the terminal and wait for it."""
    return "document.querySelector('#cmd').value = %s; document.querySelector('#prompt').requestSubmit(); await ready; " % repr(line).replace("\\\\", "\\")

def cli_js(logic_file, extra=""):
    return '''
#!/usr/bin/env node
// cli.js · the Node.js entry point (provided). Example: node cli.js help
// It passes the real file system to runCli, so the same logic that the tests check works on your disk.
const fs = require("node:fs/promises");
const { runCli } = require("./%s");
%s
runCli(process.argv.slice(2), { fs%s }).then(({ output, code }) => {
  for (const line of output) console.log(line);
  process.exitCode = code;
});
''' % (logic_file, extra, ", env: process.env" if "env" in extra else "")

LAST = "[...document.querySelectorAll('#screen div')].slice(-1)[0].textContent"
SCREEN = "document.querySelector('#screen').textContent"

# ---------------------------------------------------------------- Project 41
P41 = dict(
 number=41, level=5, appTitle="Command-Line Task Manager", logicFile="tasks.js", dataFile="memory-fs.js", data=MEMORY_FS, dataGlobal=True,
 logicIntro="a task manager for the command line. Parses arguments, applies commands to a list of tasks and keeps them in tasks.json.",
 appIntro="the browser terminal (provided).",
 summary="A to-do manager you drive from the terminal: node cli.js add \"Write report\" --priority high --due 2026-03-12, list, done, remove and stats, saved in tasks.json, with clear usage messages and exit codes.",
 problem="Command-line tools are how developers automate their work. A good one parses its arguments carefully, prints helpful usage messages, returns a non-zero exit code when something goes wrong, and keeps its data in a plain file. Writing the commands as pure functions and passing the file system in makes every command testable without touching the disk.",
 scope=SCOPE5,
 requirements=["Parse arguments: positional words, --key value options and --flag switches.", "add \"text\" [--priority low|normal|high] [--due YYYY-MM-DD] with validation and usage messages.", "list shows open tasks sorted by priority (high first) then id; --all includes done tasks; --priority filters.", "done <id> and remove <id>; an unknown id prints 'No task with id 9' and exits with code 1.", "stats prints 'n tasks: n open, n done'.", "Tasks live in tasks.json; a missing file means no tasks; a broken file is reported, never overwritten.", "help lists the commands; an unknown command exits with code 1."],
 userStories=["As a developer, I want to add a task without leaving the terminal.", "As a developer, I want scripts to know when a command failed.", "As a user, I want my tasks in a readable JSON file."],
 acceptance=["add \"Write report\" --priority high prints 'Added task 3: Write report'.", "list prints '[ ] 3 Write report (high)' before normal tasks.", "done 9 prints 'No task with id 9' with exit code 1.", "A broken tasks.json prints 'tasks.json is not valid JSON. Fix or delete it.'"],
 layers=[{"name": "Entry point", "file": "cli.js", "role": "Reads process.argv, passes node:fs/promises, prints the output, sets process.exitCode. Provided."}, {"name": "Logic", "file": "tasks.js", "role": "parseOptions, formatTask, applyCommand, runCli. Your work."}, {"name": "Test stand-in", "file": "memory-fs.js", "role": "In-memory node:fs/promises for the browser terminal and tests. Provided."}, {"name": "Browser terminal", "file": "index.html + app.js", "role": "Runs the same commands on the website. Provided."}],
 flow="argv → runCli(argv, { fs }) → load tasks.json → applyCommand(tasks, argv) → { tasks, output, code } → save when changed → print output, exit code",
 html=term_html("Task Manager", "Manage tasks with commands such as add, list, done and stats.", ['add "Write report" --priority high --due 2026-03-12', "list", "list --all", "done 1", "stats", "help"]),
 css=TERM_CSS,
 logic=[
  sec(0, "", '''
const PRIORITIES = ["high", "normal", "low"];
const USAGE_ADD = 'Usage: add "text" [--priority low|normal|high] [--due YYYY-MM-DD]';
const HELP = [
  "Commands:",
  '  add "text" [--priority low|normal|high] [--due YYYY-MM-DD]',
  "  list [--all] [--priority high]",
  "  done <id>",
  "  remove <id>",
  "  stats",
  "  help",
];
'''),
  sec(1, "walk the words: '--name value' sets flags.name = value; '--name' followed by nothing or another --option sets it to true; other words go into _", '''
// Splits arguments into positional words (_) and --options (flags).
function parseOptions(args) {
  const result = { _: [], flags: {} };
  for (let i = 0; i < args.length; i++) {
    const a = args[i];
    if (a.startsWith("--")) {
      const next = args[i + 1];
      if (next === undefined || next.startsWith("--")) result.flags[a.slice(2)] = true;
      else {
        result.flags[a.slice(2)] = next;
        i++;
      }
    } else {
      result._.push(a);
    }
  }
  return result;
}
''', ret="{ _: args, flags: {} }"),
  sec(1, "'[ ] 3 Write report (high, due 2026-03-12)': [x] when done; the brackets list the priority and due date only when present", '''
// One task as a line of text.
function formatTask(t) {
  const extra = [t.priority, t.due ? "due " + t.due : ""].filter(Boolean).join(", ");
  return (t.done ? "[x] " : "[ ] ") + t.id + " " + t.text + (extra ? " (" + extra + ")" : "");
}
''', ret='""'),
  sec(2, "dispatch on the first word: add, list, done, remove, stats, help; return { tasks, output, code, changed } and never change the input array", '''
// Applies one command to the task list (pure: returns a new list and the lines to print).
function applyCommand(tasks, args) {
  const { _: [command, ...rest], flags } = parseOptions(args);
  const fail = (line) => ({ tasks, output: [line], code: 1, changed: false });
  const findId = () => {
    const id = Number(rest[0]);
    return tasks.some((t) => t.id === id) ? id : null;
  };
  if (!command || command === "help") return { tasks, output: HELP, code: 0, changed: false };
  if (command === "add") {
    const text = rest.join(" ").trim();
    const priority = flags.priority === undefined ? "normal" : flags.priority;
    if (!text) return fail(USAGE_ADD);
    if (!PRIORITIES.includes(priority)) return fail("Priority must be low, normal or high.");
    if (flags.due !== undefined && !/^\\d{4}-\\d{2}-\\d{2}$/.test(flags.due)) return fail("Due dates look like 2026-03-12.");
    const id = tasks.reduce((max, t) => Math.max(max, t.id), 0) + 1;
    const task = { id, text, priority, done: false };
    if (flags.due) task.due = flags.due;
    return { tasks: [...tasks, task], output: ["Added task " + id + ": " + text], code: 0, changed: true };
  }
  if (command === "list") {
    const shown = tasks
      .filter((t) => (flags.all ? true : !t.done) && (flags.priority ? t.priority === flags.priority : true))
      .sort((a, b) => PRIORITIES.indexOf(a.priority) - PRIORITIES.indexOf(b.priority) || a.id - b.id);
    return { tasks, output: shown.length ? shown.map(formatTask) : ["No tasks."], code: 0, changed: false };
  }
  if (command === "done" || command === "remove") {
    const id = findId();
    if (id === null) return fail("No task with id " + (rest[0] || "?"));
    const next = command === "done" ? tasks.map((t) => (t.id === id ? { ...t, done: true } : t)) : tasks.filter((t) => t.id !== id);
    return { tasks: next, output: [(command === "done" ? "Completed task " : "Removed task ") + id], code: 0, changed: true };
  }
  if (command === "stats") {
    const done = tasks.filter((t) => t.done).length;
    return { tasks, output: [tasks.length + " tasks: " + (tasks.length - done) + " open, " + done + " done"], code: 0, changed: false };
  }
  return fail("Unknown command: " + command + ". Try help.");
}
''', ret='{ tasks, output: ["Not written yet."], code: 1, changed: false }'),
  sec(3, "read file (ENOENT → []; bad JSON or not an array → error, code 1, nothing written); applyCommand; when changed, writeFile pretty JSON plus a newline; return { output, code }", '''
// Runs one command against tasks.json. Used by cli.js (real disk) and the tests (memory-fs).
async function runCli(args, { fs, file = "tasks.json" }) {
  let tasks = [];
  try {
    tasks = JSON.parse(await fs.readFile(file, "utf8"));
    if (!Array.isArray(tasks)) throw new SyntaxError("not an array");
  } catch (e) {
    if (e.code !== "ENOENT") return { output: [file + " is not valid JSON. Fix or delete it."], code: 1 };
    tasks = [];
  }
  const r = applyCommand(tasks, args);
  if (r.changed) await fs.writeFile(file, JSON.stringify(r.tasks, null, 2) + "\\n");
  return { output: r.output, code: r.code };
}
''', ret='{ output: ["runCli is not written yet."], code: 1 }'),
 ],
 app=term_app('''
// The in-memory disk starts with two sample tasks.
const disk = memoryFs({ "tasks.json": JSON.stringify([{ id: 1, text: "Plan the sprint", priority: "normal", done: false }, { id: 2, text: "Book the venue", priority: "low", done: false }], null, 2) + "\\n" });
const execute = (args) => runCli(args, { fs: disk });
'''),
 extra={"cli.js": cli_js("tasks.js")},
 tests=[
  dict(stage=1, name="Parsing options", kind="value", expr="[parseOptions(['add', 'Write', 'report', '--priority', 'high', '--all']), parseOptions(['--due', '--all'])]", expect=[{"_": ["add", "Write", "report"], "flags": {"priority": "high", "all": True}}, {"_": [], "flags": {"due": True, "all": True}}]),
  dict(stage=1, name="Formatting tasks", kind="value", expr="[formatTask({ id: 3, text: 'Write report', priority: 'high', due: '2026-03-12', done: false }), formatTask({ id: 1, text: 'Plan', done: true })]", expect=["[ ] 3 Write report (high, due 2026-03-12)", "[x] 1 Plan"]),
  dict(stage=2, name="Adding with validation", kind="value", expr="(() => { const a = applyCommand([], ['add', 'Write report', '--priority', 'high']); return [a.output, a.tasks, applyCommand([], ['add']).output[0], applyCommand([], ['add', 'x', '--priority', 'urgent']).code, applyCommand([], ['add', 'x', '--due', 'friday']).output[0]]; })()", expect=[["Added task 1: Write report"], [{"id": 1, "text": "Write report", "priority": "high", "done": False}], 'Usage: add "text" [--priority low|normal|high] [--due YYYY-MM-DD]', 1, "Due dates look like 2026-03-12."]),
  dict(stage=2, name="Listing sorts by priority", kind="value", expr="(() => { const t = [{ id: 1, text: 'A', priority: 'low', done: false }, { id: 2, text: 'B', priority: 'high', done: false }, { id: 3, text: 'C', priority: 'normal', done: true }]; return [applyCommand(t, ['list']).output, applyCommand(t, ['list', '--all']).output.length, applyCommand(t, ['list', '--priority', 'low']).output, applyCommand([], ['list']).output]; })()", expect=[["[ ] 2 B (high)", "[ ] 1 A (low)"], 3, ["[ ] 1 A (low)"], ["No tasks."]]),
  dict(stage=2, name="done, remove, stats and errors", kind="value", expr="(() => { const t = [{ id: 1, text: 'A', priority: 'low', done: false }, { id: 2, text: 'B', priority: 'high', done: false }]; const d = applyCommand(t, ['done', '2']); return [d.output[0], d.tasks[1].done, t[1].done, applyCommand(t, ['remove', '1']).tasks.length, applyCommand(d.tasks, ['stats']).output[0], applyCommand(t, ['done', '9']).output[0], applyCommand(t, ['fly']).code]; })()", expect=["Completed task 2", True, False, 1, "2 tasks: 1 open, 1 done", "No task with id 9", 1]),
  dict(stage=3, name="runCli saves to tasks.json", kind="value", expr="(async () => { const fs = memoryFs(); const a = await runCli(['add', 'Ship it'], { fs }); const b = await runCli(['list'], { fs }); return [a, b.output, JSON.parse(fs.snapshot()['tasks.json'])[0].text]; })()", expect=[{"output": ["Added task 1: Ship it"], "code": 0}, ["[ ] 1 Ship it (normal)"], "Ship it"]),
  dict(stage=3, name="A broken file is reported and kept", kind="value", expr="(async () => { const fs = memoryFs({ 'tasks.json': '[{oops' }); const r = await runCli(['add', 'x'], { fs }); return [r, fs.snapshot()['tasks.json']]; })()", expect=[{"output": ["tasks.json is not valid JSON. Fix or delete it."], "code": 1}, "[{oops"]),
 ],
 ui=[
  dict(stage=1, name="The terminal is ready", kind="check", code="return document.querySelector('#screen').textContent.startsWith('Type help') && document.querySelector('#files').textContent.includes('Plan the sprint')", expectText="welcome line and tasks.json shown"),
  dict(stage=3, name="add and list in the terminal", kind="check", code=run_ui('add "Write report" --priority high') + "const added = " + LAST + "; " + run_ui("list") + "const lines = [...document.querySelectorAll('#screen div')].slice(-3).map((d) => d.textContent); return added === 'Added task 3: Write report' && lines.join('|') === '[ ] 3 Write report (high)|[ ] 1 Plan the sprint (normal)|[ ] 2 Book the venue (low)' && document.querySelector('#files').textContent.includes('Write report')", expectText="'Added task 3…', then high, normal, low"),
  dict(stage=3, name="Errors are shown in red", kind="check", code=run_ui("done 9") + "const last = [...document.querySelectorAll('#screen div')].slice(-1)[0]; return last.textContent === 'No task with id 9' && last.className === 'err'", expectText="'No task with id 9' as an error"),
  dict(stage=3, name="Example buttons run commands", kind="check", code="document.querySelector('[data-run=\"stats\"]').click(); await ready; return " + LAST + " === '3 tasks: 3 open, 0 done'", expectText="'3 tasks: 3 open, 0 done'"),
 ],
 stages=[
  dict(n=1, slug="arguments", title="Parse the arguments", lessons=["lesson-110", "lesson-106"], goal="Turn the words after node cli.js into positional arguments and options, and format tasks.", concepts=["process.argv", "options and flags", "formatting output"],
       steps=["Read cli.js: process.argv.slice(2) is the list of words.", "Implement parseOptions and formatTask.", "Run the tests."]),
  dict(n=2, slug="commands", title="Commands as pure functions", lessons=["lesson-110", "lesson-116"], goal="Apply add, list, done, remove, stats and help to a list of tasks.", concepts=["dispatching commands", "usage messages", "exit codes", "immutability"],
       steps=["Implement applyCommand one command at a time.", "Run the tests after each command."]),
  dict(n=3, slug="tasks-file", title="Save to tasks.json", lessons=["lesson-108", "lesson-119"], goal="Load and save tasks.json through the file system that is passed in.", concepts=["fs/promises readFile and writeFile", "ENOENT", "dependency injection"],
       steps=["Implement runCli.", "Run commands in the browser terminal.", "Download the project and run node cli.js add \"Try it\" on your computer.", "Run all the tests."]),
 ],
 troubleshooting=[("node cli.js prints nothing.", "runCli returns the lines; cli.js prints them. Check that every command returns output."), ("A typo in tasks.json wipes my tasks.", "Only treat ENOENT as 'no tasks'. Any other error must stop before writing."), ("Scripts think a failed command worked.", "Return code 1; cli.js puts it in process.exitCode.")],
 extensions=["Add an edit <id> \"new text\" command.", "Add --json to list for machine-readable output.", "Read the file name from an environment variable TASKS_FILE."],
 prompts=prompts("Command-Line Task Manager", "explain how dependency injection of fs makes my runCli testable.", "check my parseOptions for values that start with a dash, such as negative numbers.", "add an edit command with tests."),
 sampleData={"tasks.json": [{"id": 1, "text": "Plan the sprint", "priority": "normal", "done": False}, {"id": 2, "text": "Book the venue", "priority": "low", "done": False}]},
 note="Runs in Node.js 18 or later: `node cli.js help`. The website runs the same commands in a browser terminal.",
 demo="document.querySelector('[data-run=\"list\"]').click();",
)

# ---------------------------------------------------------------- Project 42
P42 = dict(
 number=42, level=5, appTitle="File Organization Utility", logicFile="organize.js", dataFile="memory-fs.js", data=MEMORY_FS, dataGlobal=True,
 logicIntro="sorts the files in a folder into subfolders by type. Plans first, moves only when asked, never overwrites, and can undo.",
 appIntro="the browser terminal (provided).",
 summary="A Node.js utility that tidies a folder: plan shows where every file would go, apply moves them into images, documents, audio and archives folders without overwriting anything, and undo puts them back from a log.",
 problem="A downloads folder fills up with hundreds of mixed files. A script can sort them, but a careless one overwrites files or moves things you cannot find again. A professional tool shows a plan first (a dry run), skips conflicts, writes a log of what it did and can undo it.",
 scope=SCOPE5,
 requirements=["Categorize by extension, ignoring case: images, documents, audio, archives, other; hidden files (starting with .) are left alone.", "plan [folder] lists every move and a summary without changing anything.", "apply [folder] creates the subfolders, moves the files, skips any whose target already exists and writes organize-log.json.", "undo moves the logged files back and deletes the log.", "A missing folder prints 'Folder not found: <name>' with exit code 1."],
 userStories=["As a user, I want to see the plan before anything moves.", "As a user, I want my existing files never to be overwritten.", "As a user, I want to undo the last run."],
 acceptance=["plan prints 'inbox/holiday.JPG → inbox/images/holiday.JPG'.", "apply prints 'Moved 5 files (archives: 1, audio: 1, documents: 1, images: 1, other: 1). Skipped 1: inbox/documents/notes.txt already exists.'", "undo prints 'Restored 5 files.'"],
 layers=[{"name": "Entry point", "file": "cli.js", "role": "Passes node:fs/promises. Provided."}, {"name": "Logic", "file": "organize.js", "role": "categoryFor, planMoves, scan, applyMoves, summarize, runCli. Your work."}, {"name": "Test stand-in", "file": "memory-fs.js", "role": "In-memory node:fs/promises. Provided."}, {"name": "Browser terminal", "file": "index.html + app.js", "role": "Provided."}],
 flow="plan → scan(fs, dir) → planMoves(dir, names) → print · apply → applyMoves(fs, moves) → { moved, skipped } → write organize-log.json · undo → read log → rename back → unlink log",
 html=term_html("File Organizer", "Sort the inbox folder by file type, then undo it.", ["plan", "apply", "undo", "plan photos", "help"]),
 css=TERM_CSS,
 logic=[
  sec(0, "", r'''
const CATEGORIES = {
  images: [".jpg", ".jpeg", ".png", ".gif", ".svg"],
  documents: [".pdf", ".docx", ".txt", ".md"],
  audio: [".mp3", ".wav"],
  archives: [".zip"],
};
const LOG_FILE = "organize-log.json";
// The folder part of a path: "inbox/images/a.png" → "inbox/images".
const dirOf = (p) => p.slice(0, p.lastIndexOf("/"));
'''),
  sec(1, "null for names starting with '.'; otherwise the category whose list holds the lower-case extension, or 'other'", r'''
// The folder a file belongs in, or null for hidden files.
function categoryFor(name) {
  if (name.startsWith(".")) return null;
  const dot = name.lastIndexOf(".");
  const ext = dot > 0 ? name.slice(dot).toLowerCase() : "";
  for (const [category, exts] of Object.entries(CATEGORIES)) if (exts.includes(ext)) return category;
  return "other";
}
''', ret="null"),
  sec(1, "one { from: dir/name, to: dir/category/name } per file that has a category", r'''
// The moves that would organize these file names.
function planMoves(dir, names) {
  return names.filter((n) => categoryFor(n) !== null).map((n) => ({ from: dir + "/" + n, to: dir + "/" + categoryFor(n) + "/" + n }));
}
''', ret="[]"),
  sec(2, "readdir with { withFileTypes: true } and keep only the files' names", r'''
// The names of the files (not folders) directly inside dir.
async function scan(fs, dir) {
  const entries = await fs.readdir(dir, { withFileTypes: true });
  return entries.filter((e) => e.isFile()).map((e) => e.name);
}
''', ret="[]"),
  sec(2, "for each move: if fs.stat(to) succeeds, skip it; otherwise mkdir the target folder (recursive) and rename; return { moved, skipped }", r'''
// Moves files, never overwriting. Returns { moved: [moves], skipped: [target paths] }.
async function applyMoves(fs, moves) {
  const moved = [];
  const skipped = [];
  for (const m of moves) {
    try {
      await fs.stat(m.to);
      skipped.push(m.to);
      continue;
    } catch (e) {
      if (e.code !== "ENOENT") throw e;
    }
    await fs.mkdir(dirOf(m.to), { recursive: true });
    await fs.rename(m.from, m.to);
    moved.push(m);
  }
  return { moved, skipped };
}
''', ret="{ moved: [], skipped: [] }"),
  sec(3, "count moves by their target folder name, sorted by name: 'documents: 2, images: 1'", r'''
// "archives: 1, images: 2" for a list of moves.
function summarize(moves) {
  const counts = {};
  for (const m of moves) {
    const cat = dirOf(m.to).split("/").pop();
    counts[cat] = (counts[cat] || 0) + 1;
  }
  return Object.keys(counts).sort().map((k) => k + ": " + counts[k]).join(", ");
}
''', ret='""'),
  sec(3, "commands plan [dir], apply [dir], undo, help (default dir 'inbox'); ENOENT on scan → 'Folder not found: <dir>' code 1; apply writes LOG_FILE; undo renames back in reverse order and unlinks the log", r'''
// Runs one command. Used by cli.js (real disk) and the tests (memory-fs).
async function runCli(args, { fs }) {
  const [command = "help", dir = "inbox"] = args;
  const files = (n) => n + (n === 1 ? " file" : " files");
  if (command === "plan" || command === "apply") {
    let names;
    try {
      names = await scan(fs, dir);
    } catch (e) {
      if (e.code === "ENOENT" || e.code === "ENOTDIR") return { output: ["Folder not found: " + dir], code: 1 };
      throw e;
    }
    const moves = planMoves(dir, names);
    if (moves.length === 0) return { output: ["Nothing to organize in " + dir + "."], code: 0 };
    if (command === "plan") {
      return { output: [...moves.map((m) => m.from + " → " + m.to), "Plan: " + files(moves.length) + " (" + summarize(moves) + "). Run apply to move them."], code: 0 };
    }
    const { moved, skipped } = await applyMoves(fs, moves);
    await fs.writeFile(LOG_FILE, JSON.stringify(moved, null, 2) + "\n");
    const out = ["Moved " + files(moved.length) + (moved.length ? " (" + summarize(moved) + ")" : "") + "."];
    if (skipped.length) out.push("Skipped " + skipped.length + ": " + skipped.map((s) => s + " already exists").join("; ") + ".");
    out.push("Undo with: undo");
    return { output: out, code: 0 };
  }
  if (command === "undo") {
    let log;
    try {
      log = JSON.parse(await fs.readFile(LOG_FILE, "utf8"));
    } catch (e) {
      return { output: ["Nothing to undo."], code: 1 };
    }
    for (const m of [...log].reverse()) await fs.rename(m.to, m.from);
    await fs.unlink(LOG_FILE);
    return { output: ["Restored " + files(log.length) + "."], code: 0 };
  }
  if (command === "help") return { output: ["Commands:", "  plan [folder]   show where files would go (default folder: inbox)", "  apply [folder]  move them, never overwriting", "  undo            put the last run back"], code: 0 };
  return { output: ["Unknown command: " + command + ". Try help."], code: 1 };
}
''', ret='{ output: ["runCli is not written yet."], code: 1 }'),
 ],
 app=term_app(r'''
// The in-memory disk: an untidy inbox (one name clashes with a file already in documents/).
const disk = memoryFs({
  "inbox/holiday.JPG": "(image bytes)",
  "inbox/report.pdf": "(pdf bytes)",
  "inbox/notes.txt": "new notes",
  "inbox/song.mp3": "(audio bytes)",
  "inbox/backup.zip": "(zip bytes)",
  "inbox/data.csv": "a,b\n1,2",
  "inbox/.DS_Store": "",
  "inbox/documents/notes.txt": "old notes",
  "photos/": "",
});
const execute = (args) => runCli(args, { fs: disk });
'''),
 extra={"cli.js": cli_js("organize.js")},
 tests=[
  dict(stage=1, name="Categories", kind="value", expr="['holiday.JPG', 'notes.txt', 'song.mp3', 'backup.zip', 'data.csv', 'README', '.DS_Store'].map(categoryFor)", expect=["images", "documents", "audio", "archives", "other", "other", None]),
  dict(stage=1, name="Planning moves", kind="value", expr="planMoves('inbox', ['a.png', '.env', 'b.pdf'])", expect=[{"from": "inbox/a.png", "to": "inbox/images/a.png"}, {"from": "inbox/b.pdf", "to": "inbox/documents/b.pdf"}]),
  dict(stage=2, name="Scanning skips folders", kind="value", expr="await scan(memoryFs({ 'in/a.txt': '1', 'in/sub/b.txt': '2', 'in/c.png': '3' }), 'in')", expect=["a.txt", "c.png"]),
  dict(stage=2, name="Moving never overwrites", kind="value", expr="(async () => { const fs = memoryFs({ 'in/a.txt': 'new', 'in/b.png': 'img', 'in/documents/a.txt': 'old' }); const r = await applyMoves(fs, planMoves('in', ['a.txt', 'b.png'])); return [r.moved.length, r.skipped, fs.snapshot()]; })()", expect=[1, ["in/documents/a.txt"], {"in/a.txt": "new", "in/documents/a.txt": "old", "in/images/b.png": "img"}]),
  dict(stage=3, name="Summaries", kind="value", expr="[summarize(planMoves('in', ['a.png', 'b.pdf', 'c.png'])), summarize([])]", expect=["documents: 1, images: 2", ""]),
  dict(stage=3, name="plan, apply and undo", kind="value", expr="(async () => { const fs = memoryFs({ 'in/a.png': '1', 'in/b.md': '2' }); const p = await runCli(['plan', 'in'], { fs }); const a = await runCli(['apply', 'in'], { fs }); const files = Object.keys(fs.snapshot()); const u = await runCli(['undo'], { fs }); return [p.output.at(-1), a.output[0], files, u.output[0], Object.keys(fs.snapshot())]; })()", expect=["Plan: 2 files (documents: 1, images: 1). Run apply to move them.", "Moved 2 files (documents: 1, images: 1).", ["in/documents/b.md", "in/images/a.png", "organize-log.json"], "Restored 2 files.", ["in/a.png", "in/b.md"]]),
  dict(stage=3, name="Errors", kind="value", expr="(async () => { const fs = memoryFs({ 'empty/': '' }); return [await runCli(['plan', 'nope'], { fs }), (await runCli(['plan', 'empty'], { fs })).output[0], (await runCli(['undo'], { fs })).code]; })()", expect=[{"output": ["Folder not found: nope"], "code": 1}, "Nothing to organize in empty.", 1]),
 ],
 ui=[
  dict(stage=1, name="The terminal shows the untidy inbox", kind="check", code="return document.querySelector('#files').textContent.includes('inbox/holiday.JPG')", expectText="inbox files listed"),
  dict(stage=3, name="plan changes nothing", kind="check", code=run_ui("plan") + "return " + SCREEN + ".includes('inbox/holiday.JPG → inbox/images/holiday.JPG') && " + LAST + " === 'Plan: 6 files (archives: 1, audio: 1, documents: 2, images: 1, other: 1). Run apply to move them.' && document.querySelector('#files').textContent.includes('── inbox/holiday.JPG')", expectText="6 moves in the plan, nothing moved"),
  dict(stage=3, name="apply skips the clash", kind="check", code=run_ui("apply") + "return " + SCREEN + ".includes('Moved 5 files (archives: 1, audio: 1, documents: 1, images: 1, other: 1).') && " + SCREEN + ".includes('Skipped 1: inbox/documents/notes.txt already exists.') && document.querySelector('#files').textContent.includes('── inbox/images/holiday.JPG')", expectText="5 moved, 1 skipped"),
  dict(stage=3, name="undo restores", kind="check", code=run_ui("undo") + "return " + LAST + " === 'Restored 5 files.' && document.querySelector('#files').textContent.includes('── inbox/holiday.JPG') && !document.querySelector('#files').textContent.includes('organize-log.json')", expectText="'Restored 5 files.'"),
 ],
 stages=[
  dict(n=1, slug="plan", title="Plan the moves", lessons=["lesson-108", "lesson-107"], goal="Decide where each file belongs without touching the disk.", concepts=["extensions and case", "pure planning functions", "dry runs"],
       steps=["Implement categoryFor and planMoves.", "Run the tests."]),
  dict(n=2, slug="move-safely", title="Move files safely", lessons=["lesson-108", "lesson-123"], goal="Read a folder and move files without ever overwriting.", concepts=["readdir withFileTypes", "stat to test existence", "mkdir recursive", "rename"],
       steps=["Implement scan and applyMoves.", "Run the tests."]),
  dict(n=3, slug="cli-and-undo", title="Commands and undo", lessons=["lesson-110", "lesson-145"], goal="Wire plan, apply and undo, with a log file.", concepts=["writing a log", "reversing operations", "helpful errors"],
       steps=["Implement summarize and runCli.", "Run plan, apply and undo in the browser terminal.", "Download the project and try it on a copy of a real folder.", "Run all the tests."]),
 ],
 troubleshooting=[("A file vanished.", "Never rename onto an existing path: stat the target first and skip it."), ("rename fails with ENOENT.", "Create the target folder first with mkdir(..., { recursive: true })."), ("undo puts files in the wrong order.", "Undo in reverse order of the moves.")],
 extensions=["Add a --by-date option that sorts into YYYY-MM folders using stat().mtime.", "Read extra categories from organize.config.json.", "Rename clashing files to name (2).ext instead of skipping."],
 prompts=prompts("File Organization Utility", "explain why my tool plans first and how applyMoves avoids overwriting.", "check my runCli for any path where files could be lost.", "add a --by-date option."),
 sampleData={"inbox-listing.json": ["holiday.JPG", "report.pdf", "notes.txt", "song.mp3", "backup.zip", "data.csv", ".DS_Store"]},
 note="Runs in Node.js 18 or later: `node cli.js plan ./Downloads`. Try it on a copy of a folder first.",
 demo="document.querySelector('[data-run=\"plan\"]').click();",
)

# ---------------------------------------------------------------- Project 43
P43 = dict(
 number=43, level=5, appTitle="CSV and JSON Data Converter", logicFile="convert.js", dataFile="memory-fs.js", data=MEMORY_FS, dataGlobal=True,
 logicIntro="CSV and JSON conversion. A real CSV parser (quotes, commas and line breaks inside fields), type inference and a command line.",
 appIntro="the browser terminal (provided).",
 summary="A Node.js converter between CSV and JSON that handles the hard parts of CSV: quoted fields, commas and line breaks inside quotes, doubled quotes, Windows line endings, numbers and booleans, and rows with the wrong number of values.",
 problem="Spreadsheets export CSV, programs want JSON, and the conversion looks trivial until a name contains a comma or a note spans two lines. Splitting on commas breaks real data. This tool parses CSV character by character, infers types carefully and reports exactly which row is wrong.",
 scope=SCOPE5,
 requirements=["Parse CSV with quoted fields, \"\" for a quote, commas and line breaks inside quotes, and \\r\\n line endings.", "The first row is the header; a row with a different number of values throws 'Row n has x values but the header has y.'", "Write CSV, quoting fields that contain a comma, quote or line break.", "Infer types: empty → null, true/false → booleans, plain decimal numbers → numbers (but not 007 or 1e3), everything else stays text.", "convert <in> <out> [--pretty] picks the direction from the extensions; preview <file.csv> shows the column types.", "Clear errors for missing files, unsupported extensions and JSON that is not an array of objects."],
 userStories=["As an analyst, I want to turn a spreadsheet export into JSON for a script.", "As a developer, I want to know which row of a CSV is broken.", "As a user, I want codes like 007 kept as text."],
 acceptance=["convert people.csv people.json prints 'Converted 3 rows: people.csv → people.json'.", "\"Lee, Ana\" stays one field.", "A short row prints 'Row 3 has 2 values but the header has 4.'", "preview people.csv prints 'name: text, age: number, member: boolean, code: text'."],
 layers=[{"name": "Entry point", "file": "cli.js", "role": "Passes node:fs/promises. Provided."}, {"name": "Logic", "file": "convert.js", "role": "parseCsv, toCsv, inferValue, typeRecords, columnTypes, runCli. Your work."}, {"name": "Test stand-in", "file": "memory-fs.js", "role": "Provided."}, {"name": "Browser terminal", "file": "index.html + app.js", "role": "Provided."}],
 flow="convert a.csv b.json → readFile → parseCsv → typeRecords → JSON.stringify → writeFile · convert a.json b.csv → JSON.parse → toCsv → writeFile",
 html=term_html("CSV ⇄ JSON Converter", "Convert people.csv to JSON and back, and preview its columns.", ["convert people.csv people.json --pretty", "preview people.csv", "convert people.json copy.csv", "convert broken.csv out.json", "help"]),
 css=TERM_CSS,
 logic=[
  sec(1, "walk the text one character at a time with a quoted flag; \"\" inside quotes is a quote; commas end fields and line breaks (\\n, \\r\\n) end rows outside quotes; drop blank lines; the first row is the header; a row of a different length throws", r'''
// Parses CSV text into { headers, records } where each record is an object of strings.
function parseCsv(text) {
  const rows = [];
  let row = [];
  let field = "";
  let quoted = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quoted) {
      if (c === '"' && text[i + 1] === '"') {
        field += '"';
        i++;
      } else if (c === '"') quoted = false;
      else field += c;
    } else if (c === '"') quoted = true;
    else if (c === ",") {
      row.push(field);
      field = "";
    } else if (c === "\n" || c === "\r") {
      if (c === "\r" && text[i + 1] === "\n") i++;
      row.push(field);
      rows.push(row);
      row = [];
      field = "";
    } else field += c;
  }
  if (field !== "" || row.length) {
    row.push(field);
    rows.push(row);
  }
  const [headers = [], ...body] = rows.filter((r) => !(r.length === 1 && r[0] === ""));
  const records = body.map((r, i) => {
    if (r.length !== headers.length) throw new Error("Row " + (i + 2) + " has " + r.length + " values but the header has " + headers.length + ".");
    return Object.fromEntries(headers.map((h, j) => [h, r[j]]));
  });
  return { headers, records };
}
''', ret="{ headers: [], records: [] }"),
  sec(1, "headers = every key in order of first appearance; quote a field (doubling quotes) when it has a comma, quote or line break; null/undefined → empty; lines joined with \\n plus a final \\n", r'''
// Writes records (objects) as CSV text.
function toCsv(records) {
  const headers = [...new Set(records.flatMap((r) => Object.keys(r)))];
  const cell = (v) => {
    const s = v === null || v === undefined ? "" : String(v);
    return /[",\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
  };
  return [headers, ...records.map((r) => headers.map((h) => r[h]))].map((row) => row.map(cell).join(",")).join("\n") + "\n";
}
''', ret='""'),
  sec(2, "'' → null; 'true'/'false' → booleans; /^-?(0|[1-9]\\d*)(\\.\\d+)?$/ → Number; otherwise the text unchanged", r'''
// Turns one CSV string into the value it most likely means.
function inferValue(text) {
  if (text === "") return null;
  if (text === "true" || text === "false") return text === "true";
  if (/^-?(0|[1-9]\d*)(\.\d+)?$/.test(text)) return Number(text);
  return text;
}
''', ret="text"),
  sec(2, "map every record to a copy with inferValue applied to each field", r'''
// Records with typed values.
function typeRecords(records) {
  return records.map((r) => Object.fromEntries(Object.entries(r).map(([k, v]) => [k, inferValue(v)])));
}
''', ret="records"),
  sec(2, "for each header: the set of typeof values (null ignored) → 'number', 'boolean', 'text' for string, 'empty' when none, 'mixed' when more than one", r'''
// The type of each column after inference.
function columnTypes(headers, typed) {
  const out = {};
  for (const h of headers) {
    const kinds = new Set(typed.map((r) => r[h]).filter((v) => v !== null).map((v) => (typeof v === "string" ? "text" : typeof v)));
    out[h] = kinds.size === 0 ? "empty" : kinds.size > 1 ? "mixed" : [...kinds][0];
  }
  return out;
}
''', ret="{}"),
  sec(3, "convert <in> <out> [--pretty]: csv→json (typed, pretty with 2 spaces when --pretty) or json→csv (must be an array of objects); preview <csv>; help; ENOENT → 'File not found: <name>'; parse errors → '<file>: <message>'; all failures exit 1", r'''
// Runs one command. Used by cli.js (real disk) and the tests (memory-fs).
async function runCli(args, { fs }) {
  const [command = "help", input, output] = args;
  const ext = (name) => (name || "").toLowerCase().split(".").pop();
  const fail = (line) => ({ output: [line], code: 1 });
  const read = async (name) => {
    try {
      return await fs.readFile(name, "utf8");
    } catch (e) {
      if (e.code === "ENOENT") return null;
      throw e;
    }
  };
  if (command === "convert") {
    if (!input || !output) return fail("Usage: convert <input.csv|json> <output.json|csv> [--pretty]");
    const from = ext(input);
    const to = ext(output);
    if (!((from === "csv" && to === "json") || (from === "json" && to === "csv"))) return fail("Convert .csv to .json or .json to .csv.");
    const text = await read(input);
    if (text === null) return fail("File not found: " + input);
    let rows;
    try {
      if (from === "csv") {
        rows = typeRecords(parseCsv(text).records);
        await fs.writeFile(output, JSON.stringify(rows, null, args.includes("--pretty") ? 2 : 0) + "\n");
      } else {
        rows = JSON.parse(text);
        if (!Array.isArray(rows) || !rows.every((r) => r && typeof r === "object" && !Array.isArray(r))) return fail(input + " must contain an array of objects.");
        await fs.writeFile(output, toCsv(rows));
      }
    } catch (e) {
      return fail(input + ": " + e.message);
    }
    return { output: ["Converted " + rows.length + (rows.length === 1 ? " row: " : " rows: ") + input + " → " + output], code: 0 };
  }
  if (command === "preview") {
    const text = await read(input);
    if (text === null) return fail("File not found: " + input);
    try {
      const { headers, records } = parseCsv(text);
      const types = columnTypes(headers, typeRecords(records));
      return { output: [records.length + " rows", headers.map((h) => h + ": " + types[h]).join(", ")], code: 0 };
    } catch (e) {
      return fail(input + ": " + e.message);
    }
  }
  if (command === "help") return { output: ["Commands:", "  convert <in.csv> <out.json> [--pretty]", "  convert <in.json> <out.csv>", "  preview <file.csv>"], code: 0 };
  return fail("Unknown command: " + command + ". Try help.");
}
''', ret='{ output: ["runCli is not written yet."], code: 1 }'),
 ],
 app=term_app(r'''
// The in-memory disk: a fictional member list (one name contains a comma, one note spans two lines) and a broken file.
const disk = memoryFs({
  "people.csv": 'name,age,member,code\r\n"Lee, Ana",34,true,007\r\nBo Chen,,false,"A""1"\r\n"Cy\nMoreau",51,true,C12\r\n',
  "broken.csv": "name,age,member,code\nAda,36\n",
});
const execute = (args) => runCli(args, { fs: disk });
'''),
 extra={"cli.js": cli_js("convert.js")},
 tests=[
  dict(stage=1, name="Quotes, commas and line breaks", kind="value", expr="parseCsv('name,note\\r\\n\"Lee, Ana\",\"Say \"\"hi\"\"\"\\r\\nBo,\"two\\nlines\"\\r\\n\\r\\n').records", expect=[{"name": "Lee, Ana", "note": "Say \"hi\""}, {"name": "Bo", "note": "two\nlines"}]),
  dict(stage=1, name="Rows of the wrong length", kind="value", expr="(() => { try { parseCsv('a,b,c\\n1,2,3\\n4,5'); } catch (e) { return e.message; } })()", expect="Row 3 has 2 values but the header has 3."),
  dict(stage=1, name="Writing CSV", kind="value", expr="toCsv([{ name: 'Lee, Ana', age: 34 }, { name: 'Bo \"B\"', note: null }])", expect="name,age,note\n\"Lee, Ana\",34,\n\"Bo \"\"B\"\"\",,\n"),
  dict(stage=2, name="Type inference", kind="value", expr="['', 'true', 'false', '42', '-3.5', '007', '1e3', '12a', 'TRUE'].map(inferValue)", expect=[None, True, False, 42, -3.5, "007", "1e3", "12a", "TRUE"]),
  dict(stage=2, name="Column types", kind="value", expr="(() => { const { headers, records } = parseCsv('a,b,c,d\\n1,x,,true\\n2,3,,false'); return columnTypes(headers, typeRecords(records)); })()", expect={"a": "number", "b": "mixed", "c": "empty", "d": "boolean"}),
  dict(stage=3, name="CSV to JSON and back", kind="value", expr="(async () => { const fs = memoryFs({ 'p.csv': 'name,age\\n\"Lee, Ana\",34\\n' }); const a = await runCli(['convert', 'p.csv', 'p.json'], { fs }); const b = await runCli(['convert', 'p.json', 'q.csv'], { fs }); return [a.output[0], fs.snapshot()['p.json'], b.output[0], fs.snapshot()['q.csv']]; })()", expect=["Converted 1 row: p.csv → p.json", "[{\"name\":\"Lee, Ana\",\"age\":34}]\n", "Converted 1 row: p.json → q.csv", "name,age\n\"Lee, Ana\",34\n"]),
  dict(stage=3, name="Clear failures", kind="value", expr="(async () => { const fs = memoryFs({ 'x.json': '{\"a\":1}', 'bad.csv': 'a,b\\n1' }); const o = async (args) => (await runCli(args, { fs })).output[0]; return [await o(['convert', 'nope.csv', 'a.json']), await o(['convert', 'x.json', 'y.txt']), await o(['convert', 'x.json', 'y.csv']), await o(['convert', 'bad.csv', 'b.json'])]; })()", expect=["File not found: nope.csv", "Convert .csv to .json or .json to .csv.", "x.json must contain an array of objects.", "bad.csv: Row 2 has 1 values but the header has 2."]),
 ],
 ui=[
  dict(stage=1, name="The sample files are listed", kind="check", code="return document.querySelector('#files').textContent.includes('── people.csv')", expectText="people.csv listed"),
  dict(stage=3, name="Converting the sample", kind="check", code=run_ui("convert people.csv people.json --pretty") + "const json = JSON.parse(disk.snapshot()['people.json']); return " + LAST + " === 'Converted 3 rows: people.csv → people.json' && json[0].name === 'Lee, Ana' && json[0].code === '007' && json[1].age === null && json[1].code === 'A\"1' && json[2].name === 'Cy\\nMoreau'", expectText="3 rows; 'Lee, Ana', '007' kept, null age"),
  dict(stage=3, name="Preview shows the column types", kind="check", code=run_ui("preview people.csv") + "return " + LAST + " === 'name: text, age: number, member: boolean, code: text'", expectText="'name: text, age: number, member: boolean, code: text'"),
  dict(stage=3, name="A broken row is named", kind="check", code=run_ui("convert broken.csv out.json") + "return " + LAST + " === 'broken.csv: Row 2 has 2 values but the header has 4.' && !('out.json' in disk.snapshot())", expectText="'broken.csv: Row 2 has 2 values…', nothing written"),
 ],
 stages=[
  dict(n=1, slug="csv-parser", title="A real CSV parser", lessons=["lesson-108", "lesson-121"], goal="Parse and write CSV correctly, including quoted fields.", concepts=["state machines", "escaping", "line endings"],
       steps=["Implement parseCsv (start with plain rows, then add quotes).", "Implement toCsv.", "Run the tests."]),
  dict(n=2, slug="types", title="Type inference", lessons=["lesson-116", "lesson-118"], goal="Turn strings into numbers, booleans and null without damaging codes such as 007.", concepts=["regular expressions", "test-first edge cases"],
       steps=["Implement inferValue, typeRecords and columnTypes.", "Run the tests."]),
  dict(n=3, slug="cli", title="The command line", lessons=["lesson-110", "lesson-108"], goal="Convert files in both directions with clear errors.", concepts=["choosing behaviour from file extensions", "writing only after success"],
       steps=["Implement runCli.", "Convert the sample in the browser terminal.", "Convert a real export with node cli.js.", "Run all the tests."]),
 ],
 troubleshooting=[("Names with commas split into two columns.", "Do not use text.split(','); track whether you are inside quotes."), ("Zip codes lose their leading zero.", "Only treat plain decimals without leading zeros as numbers."), ("Excel files show one long line.", "Some tools expect \\r\\n; parseCsv already reads both.")],
 extensions=["Add --delimiter ';' for European CSV files.", "Stream large files line by line with node:readline.", "Add --select name,age to keep only some columns."],
 prompts=prompts("CSV and JSON Data Converter", "explain how my parser handles a quote inside a quoted field.", "find CSV inputs that would break my parseCsv.", "add a --delimiter option."),
 sampleData={"people.csv.json": {"text": "name,age,member,code\n\"Lee, Ana\",34,true,007\n"}},
 note="Runs in Node.js 18 or later: `node cli.js convert people.csv people.json --pretty`.",
 demo="document.querySelector('[data-run=\"preview people.csv\"]').click();",
)

SALES = [
  {"date": "2026-02-10", "region": "North", "product": "Desk lamp", "units": 3, "price": 24.99},
  {"date": "2026-02-18", "region": "South", "product": "Notebook", "units": 10, "price": 4.5},
  {"date": "2026-03-02", "region": "North", "product": "Desk lamp", "units": 4, "price": 24.99},
  {"date": "2026-03-05", "region": "South", "product": "Notebook", "units": 20, "price": 4.5},
  {"date": "2026-03-09", "region": "North", "product": "Gel pens", "units": 12, "price": 3.25},
  {"date": "2026-03-15", "region": "West", "product": "Plant pot", "units": 5, "price": 15},
  {"date": "2026-03-21", "region": "South", "product": "Desk lamp", "units": 2, "price": 24.99},
  {"date": "2026-03-28", "region": "West", "product": "Notebook", "units": 6, "price": 4.5},
]
import json as _json

# ---------------------------------------------------------------- Project 44
P44 = dict(
 number=44, level=5, appTitle="Automated Report Generator", logicFile="report.js", dataFile="memory-fs.js", data=MEMORY_FS, dataGlobal=True,
 logicIntro="monthly sales reports. Filters and totals the data, writes a Markdown report with tables and a month-on-month comparison, and saves it to reports/.",
 appIntro="the browser terminal (provided).",
 summary="A Node.js report generator: point it at sales.json and a month and it writes reports/2026-03-sales.md with totals, a comparison with the previous month and Markdown tables by region and product. The title comes from an environment variable.",
 problem="Someone builds the same spreadsheet summary by hand every month. A script can do it in a second and never mistype a number, as long as the totals are right (money needs rounding), the Markdown is valid, the configuration lives outside the code and a month with no data is reported instead of producing an empty file.",
 scope=SCOPE5,
 requirements=["Filter sales by month (YYYY-MM) and total units and revenue by any key, highest revenue first, rounded to cents.", "Format money as $1,234.50 and build Markdown tables with right-aligned number columns.", "The report has a title, total revenue, sales and units, a comparison with the previous month (up/down n%), a region table and the top 3 products.", "generate --month YYYY-MM [--data file] writes reports/<month>-sales.md, creating the folder; the title comes from REPORT_TITLE or defaults to 'Sales report'.", "months lists the months in the data; a month without sales or a bad month format is an error with exit code 1."],
 userStories=["As a manager, I want the monthly summary in my inbox without anyone building it.", "As an operator, I want to change the title without editing code.", "As a reader, I want to see at once whether we did better than last month."],
 acceptance=["generate --month 2026-03 prints 'Wrote reports/2026-03-sales.md (19 lines)'.", "The report says 'Total revenue $380.94 from 6 sales (49 units). Revenue is up 218% on February 2026.'", "generate --month 2026-04 prints 'No sales in 2026-04.'"],
 layers=[{"name": "Entry point", "file": "cli.js", "role": "Passes node:fs/promises and process.env. Provided."}, {"name": "Logic", "file": "report.js", "role": "filterMonth, totalsBy, money, mdTable, buildReport, runCli. Your work."}, {"name": "Test stand-in", "file": "memory-fs.js", "role": "Provided."}, {"name": "Browser terminal", "file": "index.html + app.js", "role": "Provided."}],
 flow="generate --month m → read sales.json → buildReport(sales, { month, title: env.REPORT_TITLE }) → mkdir reports → writeFile reports/m-sales.md",
 html=term_html("Report Generator", "Generate a monthly Markdown report from sales.json.", ["months", "generate --month 2026-03", "generate --month 2026-02", "generate --month 2026-04", "help"], "Files (reports appear here)"),
 css=TERM_CSS,
 logic=[
  sec(0, "", r'''
// The value after --name in the arguments, or undefined.
const flag = (args, name) => {
  const i = args.indexOf("--" + name);
  return i >= 0 ? args[i + 1] : undefined;
};
const round2 = (n) => Math.round(n * 100) / 100;
'''),
  sec(1, "keep the sales whose date starts with month + '-'", r'''
// The sales in one month ("2026-03").
function filterMonth(sales, month) {
  return sales.filter((s) => s.date.startsWith(month + "-"));
}
''', ret="sales"),
  sec(1, "group by s[key]; sum units and units × price; round revenue with round2; sort by revenue, highest first", r'''
// Totals per value of key: [{ key, units, revenue }], highest revenue first.
function totalsBy(sales, key) {
  const groups = new Map();
  for (const s of sales) {
    const g = groups.get(s[key]) || { key: s[key], units: 0, revenue: 0 };
    g.units += s.units;
    g.revenue += s.units * s.price;
    groups.set(s[key], g);
  }
  return [...groups.values()].map((g) => ({ ...g, revenue: round2(g.revenue) })).sort((a, b) => b.revenue - a.revenue);
}
''', ret="[]"),
  sec(2, "'$' + toLocaleString('en-US') with exactly two decimals", r'''
// $1,234.50
function money(n) {
  return "$" + n.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}
''', ret='"$" + n'),
  sec(2, "header row, then '| --- | ---: | …' (first column left, others right), then one line per row; cells joined with ' | ' inside '| … |'", r'''
// A Markdown table as an array of lines.
function mdTable(headers, rows) {
  const line = (cells) => "| " + cells.join(" | ") + " |";
  return [line(headers), line(headers.map((h, i) => (i === 0 ? "---" : "---:"))), ...rows.map(line)];
}
''', ret="[]"),
  sec(2, "the month's sales; the title line '# <title>: March 2026'; total line with the comparison against the previous month; '## By region' and '## Top products' (top 3) tables; returns the lines joined by \\n", r'''
// The Markdown report for one month.
function buildReport(sales, { month, title = "Sales report" }) {
  const name = (m) => new Date(m + "-01T00:00:00Z").toLocaleString("en-US", { month: "long", year: "numeric", timeZone: "UTC" });
  const d = new Date(month + "-01T00:00:00Z");
  d.setUTCMonth(d.getUTCMonth() - 1);
  const prevMonth = d.toISOString().slice(0, 7);
  const rows = filterMonth(sales, month);
  const revenue = (list) => round2(list.reduce((s, x) => s + x.units * x.price, 0));
  const now = revenue(rows);
  const before = revenue(filterMonth(sales, prevMonth));
  const change = before === 0 ? "No sales in " + name(prevMonth) + " to compare." : now === before ? "Revenue is unchanged on " + name(prevMonth) + "." : "Revenue is " + (now > before ? "up " : "down ") + Math.round((Math.abs(now - before) / before) * 100) + "% on " + name(prevMonth) + ".";
  const table = (key, label, limit) => mdTable([label, "Units", "Revenue"], totalsBy(rows, key).slice(0, limit).map((t) => [t.key, String(t.units), money(t.revenue)]));
  return [
    "# " + title + ": " + name(month),
    "",
    "Total revenue " + money(now) + " from " + rows.length + " sales (" + rows.reduce((s, x) => s + x.units, 0) + " units). " + change,
    "",
    "## By region",
    "",
    ...table("region", "Region"),
    "",
    "## Top products",
    "",
    ...table("product", "Product", 3),
  ].join("\n");
}
''', ret='""'),
  sec(3, "generate: check --month matches YYYY-MM, read the data file (default sales.json), refuse an empty month, mkdir reports (recursive) and write reports/<month>-sales.md; months: '<month>: n sales' per month; title from env.REPORT_TITLE", r'''
// Runs one command. env holds the environment variables (process.env in Node).
async function runCli(args, { fs, env = {} }) {
  const [command = "help"] = args;
  const fail = (line) => ({ output: [line], code: 1 });
  const load = async () => JSON.parse(await fs.readFile(flag(args, "data") || "sales.json", "utf8"));
  if (command === "generate") {
    const month = flag(args, "month");
    if (!/^\d{4}-(0[1-9]|1[0-2])$/.test(month || "")) return fail("Usage: generate --month YYYY-MM [--data sales.json]");
    let sales;
    try {
      sales = await load();
    } catch (e) {
      return fail(e.code === "ENOENT" ? "Data file not found: " + (flag(args, "data") || "sales.json") : "The data file is not valid JSON.");
    }
    if (filterMonth(sales, month).length === 0) return fail("No sales in " + month + ".");
    const report = buildReport(sales, { month, title: env.REPORT_TITLE || "Sales report" });
    const file = "reports/" + month + "-sales.md";
    await fs.mkdir("reports", { recursive: true });
    await fs.writeFile(file, report + "\n");
    return { output: ["Wrote " + file + " (" + report.split("\n").length + " lines)"], code: 0 };
  }
  if (command === "months") {
    const sales = await load();
    const counts = {};
    for (const s of sales) counts[s.date.slice(0, 7)] = (counts[s.date.slice(0, 7)] || 0) + 1;
    return { output: Object.keys(counts).sort().map((m) => m + ": " + counts[m] + " sales"), code: 0 };
  }
  if (command === "help") return { output: ["Commands:", "  generate --month YYYY-MM [--data sales.json]", "  months", "Environment: REPORT_TITLE sets the report title."], code: 0 };
  return fail("Unknown command: " + command + ". Try help.");
}
''', ret='{ output: ["runCli is not written yet."], code: 1 }'),
 ],
 app=term_app('''
// The in-memory disk holds fictional sales data. REPORT_TITLE plays the part of an environment variable.
const disk = memoryFs({ "sales.json": JSON.stringify(%s, null, 2) + "\\n" });
const env = { REPORT_TITLE: "Northwind Stationery sales" };
const execute = (args) => runCli(args, { fs: disk, env });
''' % _json.dumps(SALES)),
 extra={"cli.js": cli_js("report.js", "// Set the environment variable REPORT_TITLE to change the title, e.g. REPORT_TITLE=\"Team sales\" node cli.js generate --month 2026-03")},
 tests=[
  dict(stage=1, name="Filtering by month", kind="value", expr="filterMonth(%s, '2026-02').map((s) => s.product)" % _json.dumps(SALES), expect=["Desk lamp", "Notebook"]),
  dict(stage=1, name="Totals by region", kind="value", expr="totalsBy(filterMonth(%s, '2026-03'), 'region')" % _json.dumps(SALES), expect=[{"key": "South", "units": 22, "revenue": 139.98}, {"key": "North", "units": 16, "revenue": 138.96}, {"key": "West", "units": 11, "revenue": 102}]),
  dict(stage=2, name="Money and tables", kind="value", expr="[money(1234.5), money(0), mdTable(['Region', 'Units'], [['North', '16']])]", expect=["$1,234.50", "$0.00", ["| Region | Units |", "| --- | ---: |", "| North | 16 |"]]),
  dict(stage=2, name="The report", kind="value", expr="buildReport(%s, { month: '2026-03' }).split('\\n').filter((l, i) => [0, 2, 8, 18].includes(i))" % _json.dumps(SALES), expect=["# Sales report: March 2026", "Total revenue $380.94 from 6 sales (49 units). Revenue is up 218% on February 2026.", "| South | 22 | $139.98 |", "| Plant pot | 5 | $75.00 |"]),
  dict(stage=2, name="Comparisons", kind="value", expr="[buildReport([{ date: '2026-01-05', region: 'N', product: 'A', units: 1, price: 10 }], { month: '2026-01', title: 'T' }).split('\\n')[2], buildReport([{ date: '2025-12-05', region: 'N', product: 'A', units: 2, price: 10 }, { date: '2026-01-05', region: 'N', product: 'A', units: 1, price: 10 }], { month: '2026-01' }).split('\\n')[2]]", expect=["Total revenue $10.00 from 1 sales (1 units). No sales in December 2025 to compare.", "Total revenue $10.00 from 1 sales (1 units). Revenue is down 50% on December 2025."]),
  dict(stage=3, name="generate writes the file", kind="value", expr="(async () => { const fs = memoryFs({ 'sales.json': JSON.stringify(%s) }); const r = await runCli(['generate', '--month', '2026-03'], { fs, env: { REPORT_TITLE: 'Team sales' } }); return [r, fs.snapshot()['reports/2026-03-sales.md'].split('\\n')[0]]; })()" % _json.dumps(SALES), expect=[{"output": ["Wrote reports/2026-03-sales.md (19 lines)"], "code": 0}, "# Team sales: March 2026"]),
  dict(stage=3, name="Errors and months", kind="value", expr="(async () => { const fs = memoryFs({ 'sales.json': JSON.stringify(%s) }); const o = async (a) => (await runCli(a, { fs })).output; return [await o(['generate', '--month', '2026-04']), await o(['generate', '--month', 'March']), await o(['generate', '--month', '2026-03', '--data', 'x.json']), await o(['months'])]; })()" % _json.dumps(SALES), expect=[["No sales in 2026-04."], ["Usage: generate --month YYYY-MM [--data sales.json]"], ["Data file not found: x.json"], ["2026-02: 2 sales", "2026-03: 6 sales"]]),
 ],
 ui=[
  dict(stage=1, name="The data file is listed", kind="check", code="return document.querySelector('#files').textContent.includes('── sales.json')", expectText="sales.json listed"),
  dict(stage=3, name="Generating the March report", kind="check", code=run_ui("generate --month 2026-03") + "const md = disk.snapshot()['reports/2026-03-sales.md']; return " + LAST + " === 'Wrote reports/2026-03-sales.md (19 lines)' && md.startsWith('# Northwind Stationery sales: March 2026') && document.querySelector('#files').textContent.includes('## Top products')", expectText="report written with the environment title"),
  dict(stage=3, name="An empty month is an error", kind="check", code=run_ui("generate --month 2026-04") + "const last = [...document.querySelectorAll('#screen div')].slice(-1)[0]; return last.textContent === 'No sales in 2026-04.' && last.className === 'err'", expectText="'No sales in 2026-04.'"),
 ],
 stages=[
  dict(n=1, slug="totals", title="Filter and total", lessons=["lesson-108", "lesson-116"], goal="Pick a month's sales and total them by any field.", concepts=["grouping with Map", "rounding money", "sorting results"],
       steps=["Implement filterMonth and totalsBy.", "Run the tests."]),
  dict(n=2, slug="markdown", title="Build the Markdown report", lessons=["lesson-145", "lesson-116"], goal="Format money, build tables and write the report text.", concepts=["toLocaleString", "Markdown tables", "date arithmetic in UTC"],
       steps=["Implement money and mdTable.", "Implement buildReport.", "Run the tests."]),
  dict(n=3, slug="generate", title="Generate files with configuration", lessons=["lesson-109", "lesson-110", "lesson-108"], goal="Write reports/<month>-sales.md with the title from the environment.", concepts=["environment variables", "mkdir recursive", "validating arguments"],
       steps=["Implement runCli.", "Generate March and February in the browser terminal.", "Run REPORT_TITLE=\"My report\" node cli.js generate --month 2026-03 on your computer.", "Run all the tests."]),
 ],
 troubleshooting=[("Totals show 380.94000000000005.", "Round money to cents after adding (round2)."), ("The report says 'NaN%'.", "The previous month had no sales; report that instead of dividing by zero."), ("REPORT_TITLE is ignored.", "cli.js passes process.env as env; read env.REPORT_TITLE in runCli.")],
 extensions=["Add --format html that wraps the report in a simple page.", "Generate every month at once with generate --all.", "Add a chart of daily revenue as a Markdown bar of █ characters."],
 prompts=prompts("Automated Report Generator", "explain how my buildReport compares with the previous month.", "check my totals for floating-point rounding problems.", "add an --all option that writes one report per month."),
 sampleData={"sales.json": SALES},
 note="Runs in Node.js 18 or later: `node cli.js generate --month 2026-03`. Set REPORT_TITLE to change the title.",
 demo="document.querySelector('[data-run=\"generate --month 2026-03\"]').click();",
)

STATUS_TEXT_JS = '{ 200: "OK", 201: "Created", 204: "No Content", 400: "Bad Request", 401: "Unauthorized", 403: "Forbidden", 404: "Not Found", 405: "Method Not Allowed", 422: "Unprocessable Content", 429: "Too Many Requests", 500: "Internal Server Error" }'

def console_html(title, intro, examples, extra_fields=""):
    ex = "\n".join("    <button type=\"button\" data-req='%s'>%s</button>" % (_json.dumps(e).replace("'", "&#39;"), (e[0] + " " + e[1]).replace("&", "&amp;").replace("<", "&lt;")) for e in examples)
    return '''
<main class="app wide">
  <h1>%s</h1>
  <p class="small muted">%s On the website the requests go straight to the handler function; the downloaded project serves the same handler with <code>node server.js</code>.</p>
  <div class="examples" aria-label="Example requests">
%s
  </div>
  <form id="request" novalidate>
    <div class="row">
      <div class="field"><label for="method">Method</label><select id="method"><option>GET</option><option>POST</option><option>PATCH</option><option>DELETE</option></select></div>
      <div class="field" style="flex:1"><label for="path">Path</label><input id="path" value="/products" autocomplete="off" spellcheck="false"></div>%s
      <button type="submit">Send</button>
    </div>
    <div class="field"><label for="body">JSON body</label><textarea id="body" rows="3" spellcheck="false"></textarea></div>
  </form>
  <p id="status" role="status" class="muted">No request yet.</p>
  <pre id="headers"></pre>
  <pre id="response" tabindex="0" aria-label="Response body"></pre>
</main>
''' % (title, intro, ex, extra_fields)

CONSOLE_CSS = ".app.wide { max-width: 900px; }\npre { background: #f4f6fa; padding: 10px; border-radius: 8px; overflow: auto; max-height: 300px; font-size: 13px; }\n#path, #body { font-family: ui-monospace, monospace; }\n.examples { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 8px; }\n.examples button { font: 12px ui-monospace, monospace; background: #e7ebf3; color: #1b1f2a; padding: 4px 8px; }"

def console_app(setup):
    """All of app.js for an API console (provided). setup defines `async function call(method, path, body)` returning { status, headers, body }."""
    return [sec(0, "", '''
// app.js · the API console (provided). It calls the same handler that server.js serves over HTTP.
const $ = (id) => document.querySelector("#" + id);
const STATUS_TEXT = %s;
let ready = Promise.resolve();
let last = null; // the last response, for tests
''' % STATUS_TEXT_JS + setup.strip("\n") + '''
// Sends the request in the form and shows the response.
async function send() {
  const method = $("method").value;
  const body = method === "POST" || method === "PATCH" ? $("body").value : null;
  const r = await call(method, $("path").value.trim(), body);
  last = r;
  $("status").textContent = r.status + " " + (STATUS_TEXT[r.status] || "");
  $("status").className = r.status < 400 ? "ok" : "bad";
  $("headers").textContent = Object.entries(r.headers || {}).map(([k, v]) => k + ": " + v).join("\\n");
  $("response").textContent = r.body === undefined ? "(no body)" : JSON.stringify(r.body, null, 2);
}
$("request").addEventListener("submit", (event) => {
  event.preventDefault();
  ready = send();
});
document.querySelector(".examples").addEventListener("click", (event) => {
  const b = event.target.closest("[data-req]");
  if (!b) return;
  const [method, path, body] = JSON.parse(b.dataset.req);
  $("method").value = method;
  $("path").value = path;
  $("body").value = body || "";
  ready = send();
});
''')]

def send_ui(method, path, body=None):
    return "document.querySelector('#method').value = %s; document.querySelector('#path').value = %s; document.querySelector('#body').value = %s; document.querySelector('#request').requestSubmit(); await ready; " % (_json.dumps(method), _json.dumps(path), _json.dumps(body or ""))

SERVER_JS = '''
#!/usr/bin/env node
// server.js · serves the handler over real HTTP (provided). Run: node server.js, then open http://localhost:3000/products
// Try: curl -X POST localhost:3000/products -H "Content-Type: application/json" -d '{"name":"Mug","price":8,"stock":5}'
const http = require("node:http");
const api = require("./%s");
%s
const PORT = Number(process.env.PORT) || 3000;
http
  .createServer((req, res) => {
    let body = "";
    req.on("data", (chunk) => (body += chunk));
    req.on("end", () => {
      const r = %s;
      res.writeHead(r.status, { ...(r.body === undefined ? {} : { "Content-Type": "application/json" }), ...r.headers });
      res.end(r.body === undefined ? undefined : JSON.stringify(r.body));
    });
  })
  .listen(PORT, () => console.log("API listening on http://localhost:" + PORT));
'''

# ---------------------------------------------------------------- Project 45
P45 = dict(
 number=45, level=5, appTitle="REST API for Product Management", logicFile="api.js",
 logicIntro="a REST API as a pure function: handle(request, store) returns { status, headers, body }. A router with :params, validation and an in-memory store.",
 appIntro="the API console (provided).",
 summary="A product-management REST API: a router with path parameters and 404/405 handling, validation that names every bad field, an in-memory store with filtering and pagination, and correct status codes (200, 201 with Location, 204, 400, 404, 405, 422). node server.js serves it over HTTP.",
 problem="An API is a contract: clients rely on its URLs, status codes and error shapes. Writing the API as a pure function from request to response means every rule (a missing product is 404, invalid data is 422 with field messages, a wrong method is 405 with an Allow header) can be tested without starting a server, and the same function can be served by node:http.",
 scope="Level 5 is professional Node.js work, so the logic file is the project. `server.js` (provided) serves your handler with node:http: `node server.js`. On the website, `app.js` (provided) is an API console that calls the same handler directly.",
 requirements=["Routes: GET /health, GET and POST /products, GET, PATCH and DELETE /products/:id.", "An unknown path is 404; a known path with the wrong method is 405 with an Allow header.", "Products need a name (1–60 characters), a price of at least 0 and a whole stock of at least 0; category defaults to 'other'.", "POST returns 201 with a Location header; PATCH validates only the fields sent; DELETE returns 204 with no body.", "A body that is not JSON is 400; invalid fields are 422 with { error, fields }.", "GET /products supports ?category= and ?limit= and ?page=, with an X-Total-Count header."],
 userStories=["As a client developer, I want predictable status codes and error shapes.", "As a shop owner, I want to add, change and remove products.", "As a tester, I want to test the API without starting a server."],
 acceptance=["POST /products with {\"name\":\"Mug\",\"price\":8,\"stock\":5} returns 201 and Location: /products/4.", "PATCH /products/2 with {\"price\":-1} returns 422 and the price message.", "PUT /products/1 returns 405 with Allow: GET, PATCH, DELETE.", "GET /products?limit=2&page=2 returns 1 product and X-Total-Count: 3."],
 layers=[{"name": "HTTP server", "file": "server.js", "role": "node:http adapter around handle(). Provided."}, {"name": "API", "file": "api.js", "role": "ROUTES, matchRoute, validateProduct, createStore, handle. Your work."}, {"name": "API console", "file": "index.html + app.js", "role": "Sends requests to handle() on the website. Provided."}],
 flow="request → matchRoute(ROUTES, method, path) → 404 / 405 / route → parse JSON body → validateProduct → store → { status, headers, body }",
 html=console_html("Product API", "Send requests to the product API.", [["GET", "/products", ""], ["GET", "/products/2", ""], ["POST", "/products", "{\"name\": \"Mug\", \"price\": 8, \"stock\": 5}"], ["PATCH", "/products/2", "{\"price\": -1}"], ["DELETE", "/products/3", ""], ["GET", "/products?limit=2&page=2", ""]]),
 css=CONSOLE_CSS,
 logic=[
  sec(0, "", r'''
const ROUTES = [
  { method: "GET", pattern: "/health", name: "health" },
  { method: "GET", pattern: "/products", name: "list" },
  { method: "POST", pattern: "/products", name: "create" },
  { method: "GET", pattern: "/products/:id", name: "read" },
  { method: "PATCH", pattern: "/products/:id", name: "update" },
  { method: "DELETE", pattern: "/products/:id", name: "remove" },
];
// Fictional starting data.
const SEED = [
  { id: 1, name: "Desk lamp", price: 24.99, category: "home", stock: 12 },
  { id: 2, name: "Notebook", price: 4.5, category: "office", stock: 40 },
  { id: 3, name: "Water bottle", price: 12, category: "outdoor", stock: 0 },
];
// A response object.
const reply = (status, body, headers = {}) => ({ status, headers, body });
'''),
  sec(1, "split pattern and path on '/'; same length; ':name' segments capture decodeURIComponent(value); other segments must be equal; return params or null", r'''
// Matches "/products/:id" against "/products/7" → { id: "7" }, or null.
function matchPath(pattern, path) {
  const p = pattern.split("/").filter(Boolean);
  const s = path.split("/").filter(Boolean);
  if (p.length !== s.length) return null;
  const params = {};
  for (let i = 0; i < p.length; i++) {
    if (p[i].startsWith(":")) params[p[i].slice(1)] = decodeURIComponent(s[i]);
    else if (p[i] !== s[i]) return null;
  }
  return params;
}
''', ret="null"),
  sec(1, "routes whose pattern matches the path; none → { status: 404 }; one with this method → { status: 200, name, params }; otherwise { status: 405, allow: 'GET, PATCH, DELETE' }", r'''
// Finds the route for a method and path.
function matchRoute(routes, method, path) {
  const hits = routes.map((r) => ({ r, params: matchPath(r.pattern, path) })).filter((h) => h.params);
  if (hits.length === 0) return { status: 404 };
  const hit = hits.find((h) => h.r.method === method);
  return hit ? { status: 200, name: hit.r.name, params: hit.params } : { status: 405, allow: hits.map((h) => h.r.method).join(", ") };
}
''', ret="{ status: 404 }"),
  sec(2, "input must be an object; check name (string, 1–60 after trim), price (number >= 0), stock (integer >= 0), category (string) — in partial mode only the fields present; return { ok: true, value } or { ok: false, errors }", r'''
// Validates product data. partial: true checks only the fields that are present (for PATCH).
function validateProduct(input, { partial = false } = {}) {
  if (!input || typeof input !== "object" || Array.isArray(input)) return { ok: false, errors: { body: "Send a JSON object." } };
  const errors = {};
  const value = {};
  const has = (k) => input[k] !== undefined;
  if (has("name") || !partial) {
    const name = typeof input.name === "string" ? input.name.trim() : "";
    if (name.length < 1 || name.length > 60) errors.name = "Name is required (1–60 characters).";
    else value.name = name;
  }
  if (has("price") || !partial) {
    if (typeof input.price !== "number" || !(input.price >= 0)) errors.price = "Price must be a number of at least 0.";
    else value.price = input.price;
  }
  if (has("stock") || !partial) {
    if (!Number.isInteger(input.stock) || input.stock < 0) errors.stock = "Stock must be a whole number of at least 0.";
    else value.stock = input.stock;
  }
  if (has("category")) {
    if (typeof input.category !== "string" || !input.category.trim()) errors.category = "Category must be text.";
    else value.category = input.category.trim();
  } else if (!partial) value.category = "other";
  return Object.keys(errors).length ? { ok: false, errors } : { ok: true, value };
}
''', ret='{ ok: false, errors: { body: "Not written yet." } }'),
  sec(2, "keep a private copy of the items and nextId; list({ category, limit, page }) → { items, total }; get; create (adds id); update (merges, null when missing); remove (true/false)", r'''
// An in-memory store. Each call returns copies so callers cannot change the stored items.
function createStore(seed) {
  let items = seed.map((p) => ({ ...p }));
  let nextId = items.reduce((max, p) => Math.max(max, p.id), 0) + 1;
  return {
    list({ category, limit, page = 1 } = {}) {
      const all = items.filter((p) => !category || p.category === category);
      const shown = limit ? all.slice((page - 1) * limit, page * limit) : all;
      return { items: shown.map((p) => ({ ...p })), total: all.length };
    },
    get(id) {
      const p = items.find((x) => x.id === id);
      return p ? { ...p } : null;
    },
    create(data) {
      const p = { id: nextId++, ...data };
      items.push(p);
      return { ...p };
    },
    update(id, data) {
      const p = items.find((x) => x.id === id);
      if (!p) return null;
      Object.assign(p, data, { id });
      return { ...p };
    },
    remove(id) {
      const before = items.length;
      items = items.filter((x) => x.id !== id);
      return items.length < before;
    },
  };
}
''', ret="null"),
  sec(3, "new URL(req.url, 'http://localhost'); route (404 / 405 with Allow); parse JSON for POST/PATCH (400); then health, list (limit must be a positive whole number, X-Total-Count), read, create (422 / 201 + Location), update (404 / 422 / 200), remove (204 / 404)", r'''
// The whole API: { method, url, body } → { status, headers, body }.
function handle(req, store) {
  const url = new URL(req.url, "http://localhost");
  const path = url.pathname.replace(/\/+$/, "") || "/";
  const m = matchRoute(ROUTES, req.method, path);
  if (m.status === 404) return reply(404, { error: "No route for " + path });
  if (m.status === 405) return reply(405, { error: req.method + " is not allowed on " + path }, { Allow: m.allow });
  const id = Number(m.params.id);
  const notFound = () => reply(404, { error: "Product " + m.params.id + " not found" });
  let body = null;
  if (req.method === "POST" || req.method === "PATCH") {
    try {
      body = JSON.parse(req.body || "");
    } catch (e) {
      return reply(400, { error: "The body must be valid JSON." });
    }
  }
  if (m.name === "health") return reply(200, { status: "ok" });
  if (m.name === "list") {
    const limit = url.searchParams.has("limit") ? Number(url.searchParams.get("limit")) : undefined;
    if (limit !== undefined && !(Number.isInteger(limit) && limit > 0)) return reply(400, { error: "limit must be a positive whole number." });
    const { items, total } = store.list({ category: url.searchParams.get("category") || undefined, limit, page: Number(url.searchParams.get("page")) || 1 });
    return reply(200, items, { "X-Total-Count": String(total) });
  }
  if (m.name === "read") return store.get(id) ? reply(200, store.get(id)) : notFound();
  if (m.name === "create") {
    const v = validateProduct(body);
    if (!v.ok) return reply(422, { error: "Validation failed", fields: v.errors });
    const p = store.create(v.value);
    return reply(201, p, { Location: "/products/" + p.id });
  }
  if (m.name === "update") {
    if (!store.get(id)) return notFound();
    const v = validateProduct(body, { partial: true });
    if (!v.ok) return reply(422, { error: "Validation failed", fields: v.errors });
    return reply(200, store.update(id, v.value));
  }
  return store.remove(id) ? reply(204, undefined) : notFound();
}
''', ret='reply(501, { error: "handle is not written yet." })'),
 ],
 app=console_app('''
const store = createStore(SEED);
// Sends a request straight to the handler (server.js does the same over HTTP).
async function call(method, path, body) {
  return handle({ method, url: path, body }, store);
}
'''),
 extra={"server.js": SERVER_JS % ("api.js", "const store = api.createStore(api.SEED);", "api.handle({ method: req.method, url: req.url, body: body || null }, store)")},
 tests=[
  dict(stage=1, name="Matching paths", kind="value", expr="[matchPath('/products/:id', '/products/7'), matchPath('/products/:id', '/products'), matchPath('/products', '/users'), matchPath('/a/:x', '/a/b%20c')]", expect=[{"id": "7"}, None, None, {"x": "b c"}]),
  dict(stage=1, name="404 and 405", kind="value", expr="[matchRoute(ROUTES, 'GET', '/products/3'), matchRoute(ROUTES, 'PUT', '/products/3'), matchRoute(ROUTES, 'GET', '/orders')]", expect=[{"status": 200, "name": "read", "params": {"id": "3"}}, {"status": 405, "allow": "GET, PATCH, DELETE"}, {"status": 404}]),
  dict(stage=2, name="Validation names every bad field", kind="value", expr="[validateProduct({ name: ' Mug ', price: 8, stock: 5 }), validateProduct({ name: '', price: -1, stock: 1.5 }).errors, validateProduct({ price: 3 }, { partial: true }), validateProduct([1]).ok]", expect=[{"ok": True, "value": {"name": "Mug", "price": 8, "stock": 5, "category": "other"}}, {"name": "Name is required (1–60 characters).", "price": "Price must be a number of at least 0.", "stock": "Stock must be a whole number of at least 0."}, {"ok": True, "value": {"price": 3}}, False]),
  dict(stage=2, name="The store", kind="value", expr="(() => { const s = createStore(SEED); const a = s.create({ name: 'Mug' }); s.update(2, { price: 5 }); const page = s.list({ limit: 2, page: 2 }); const removed = [s.remove(1), s.remove(1)]; const copy = s.get(2); copy.price = 0; return [a.id, s.get(2).price, page.items.map((p) => p.id), page.total, removed, s.list({ category: 'office' }).total, SEED[1].price]; })()", expect=[4, 5, [3, 4], 4, [True, False], 1, 4.5]),
  dict(stage=3, name="Creating and reading", kind="value", expr="(() => { const s = createStore(SEED); const c = handle({ method: 'POST', url: '/products', body: '{\"name\":\"Mug\",\"price\":8,\"stock\":5}' }, s); const r = handle({ method: 'GET', url: '/products/4' }, s); return [c.status, c.headers.Location, r.body.name, handle({ method: 'GET', url: '/products/99' }, s).status]; })()", expect=[201, "/products/4", "Mug", 404]),
  dict(stage=3, name="Errors: 400, 405, 422", kind="value", expr="(() => { const s = createStore(SEED); const bad = handle({ method: 'POST', url: '/products', body: '{oops' }, s); const put = handle({ method: 'PUT', url: '/products/1' }, s); const inv = handle({ method: 'PATCH', url: '/products/2', body: '{\"price\":-1}' }, s); return [bad.status, put.status, put.headers.Allow, inv.status, inv.body.fields]; })()", expect=[400, 405, "GET, PATCH, DELETE", 422, {"price": "Price must be a number of at least 0."}]),
  dict(stage=3, name="Lists, pages and deletes", kind="value", expr="(() => { const s = createStore(SEED); const p = handle({ method: 'GET', url: '/products?limit=2&page=2' }, s); const d = handle({ method: 'DELETE', url: '/products/3' }, s); return [p.body.map((x) => x.id), p.headers['X-Total-Count'], d.status, d.body === undefined, handle({ method: 'DELETE', url: '/products/3' }, s).status, handle({ method: 'GET', url: '/products?limit=0' }, s).status, handle({ method: 'GET', url: '/health/' }, s).body]; })()", expect=[[3], "3", 204, True, 404, 400, {"status": "ok"}]),
 ],
 ui=[
  dict(stage=1, name="The console is ready", kind="check", code="return document.querySelector('#status').textContent === 'No request yet.' && document.querySelectorAll('.examples button').length === 6", expectText="console with 6 example requests"),
  dict(stage=3, name="GET /products", kind="check", code=send_ui("GET", "/products") + "return document.querySelector('#status').textContent === '200 OK' && document.querySelector('#headers').textContent === 'X-Total-Count: 3' && JSON.parse(document.querySelector('#response').textContent).length === 3", expectText="'200 OK', X-Total-Count: 3"),
  dict(stage=3, name="POST creates with a Location", kind="check", code=send_ui("POST", "/products", "{\"name\": \"Mug\", \"price\": 8, \"stock\": 5}") + "return document.querySelector('#status').textContent === '201 Created' && document.querySelector('#headers').textContent === 'Location: /products/4'", expectText="'201 Created', Location: /products/4"),
  dict(stage=3, name="Validation errors are 422", kind="check", code="document.querySelector('[data-req*=\"PATCH\"]').click(); await ready; return document.querySelector('#status').textContent === '422 Unprocessable Content' && document.querySelector('#status').className === 'bad' && last.body.fields.price === 'Price must be a number of at least 0.'", expectText="'422 Unprocessable Content'"),
  dict(stage=3, name="DELETE has no body", kind="check", code=send_ui("DELETE", "/products/3") + "return document.querySelector('#status').textContent === '204 No Content' && document.querySelector('#response').textContent === '(no body)'", expectText="'204 No Content', no body"),
 ],
 stages=[
  dict(n=1, slug="router", title="The router", lessons=["lesson-113", "lesson-112"], goal="Match methods and paths, with parameters, 404 and 405.", concepts=["path parameters", "404 versus 405", "the Allow header"],
       steps=["Read ROUTES.", "Implement matchPath and matchRoute.", "Run the tests."]),
  dict(n=2, slug="validation-and-store", title="Validation and the store", lessons=["lesson-121", "lesson-114"], goal="Validate product data and keep products in a store.", concepts=["field-level error messages", "partial updates", "returning copies"],
       steps=["Implement validateProduct.", "Implement createStore.", "Run the tests."]),
  dict(n=3, slug="handler", title="The request handler", lessons=["lesson-111", "lesson-112", "lesson-117"], goal="Turn requests into correct responses.", concepts=["status codes", "201 and Location", "204 without a body", "query parameters"],
       steps=["Implement handle.", "Send the example requests in the console.", "Download the project, run node server.js and call it with curl.", "Run all the tests."]),
 ],
 troubleshooting=[("Every unknown method returns 404.", "If the path matches a route with another method, return 405 with Allow."), ("DELETE returns 'null' as the body.", "A 204 has no body; leave body undefined so server.js sends nothing."), ("Changing a returned product changes the store.", "Return copies ({ ...p }) from the store.")],
 extensions=["Add PUT /products/:id that replaces the whole product (all fields required).", "Add ?sort=price and ?sort=-price.", "Log each request as 'METHOD path → status in n ms' in server.js."],
 prompts=prompts("REST API for Product Management", "explain when my API should answer 400, 404, 405 and 422.", "review my handle() for responses that break REST conventions.", "add sorting with tests."),
 sampleData={"products.json": [{"id": 1, "name": "Desk lamp", "price": 24.99, "category": "home", "stock": 12}]},
 note="Runs in Node.js 18 or later: `node server.js`, then open http://localhost:3000/products or use curl.",
 demo="document.querySelector('[data-req]').click();",
)
