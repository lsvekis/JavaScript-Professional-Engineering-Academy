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
  // TODO (stage 2): dispatch on the first word: add, list, done, remove, stats, help; return { tasks, output, code, changed } and never change the input array
  return { tasks, output: ["Not written yet."], code: 1, changed: false };
}

// Runs one command against tasks.json. Used by cli.js (real disk) and the tests (memory-fs).
async function runCli(args, { fs, file = "tasks.json" }) {
  // TODO (stage 3): read file (ENOENT → []; bad JSON or not an array → error, code 1, nothing written); applyCommand; when changed, writeFile pretty JSON plus a newline; return { output, code }
  return { output: ["runCli is not written yet."], code: 1 };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { PRIORITIES, USAGE_ADD, HELP, parseOptions, formatTask, applyCommand, runCli };
}
