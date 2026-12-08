// tasks.js · a task manager for the command line. Parses arguments, applies commands to a list of tasks and keeps them in tasks.json.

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

// One task as a line of text.
function formatTask(t) {
  const extra = [t.priority, t.due ? "due " + t.due : ""].filter(Boolean).join(", ");
  return (t.done ? "[x] " : "[ ] ") + t.id + " " + t.text + (extra ? " (" + extra + ")" : "");
}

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
    if (flags.due !== undefined && !/^\d{4}-\d{2}-\d{2}$/.test(flags.due)) return fail("Due dates look like 2026-03-12.");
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
  if (r.changed) await fs.writeFile(file, JSON.stringify(r.tasks, null, 2) + "\n");
  return { output: r.output, code: r.code };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { PRIORITIES, USAGE_ADD, HELP, parseOptions, formatTask, applyCommand, runCli };
}
