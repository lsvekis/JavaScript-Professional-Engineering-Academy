// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
// The browser loads memory-fs.js first as a script; in Node its values become globals the same way.
Object.assign(globalThis, require(path.join(__dirname, "../solution/memory-fs.js")));
const lib = Object.assign({}, require(path.join(__dirname, "../solution/memory-fs.js")), require(path.join(__dirname, "../solution/tasks.js")));
const { HELP, PRIORITIES, USAGE_ADD, applyCommand, formatTask, memoryFs, parseOptions, runCli } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Parsing options", () => {
  same([parseOptions(['add', 'Write', 'report', '--priority', 'high', '--all']), parseOptions(['--due', '--all'])], [{"_": ["add", "Write", "report"], "flags": {"priority": "high", "all": true}}, {"_": [], "flags": {"due": true, "all": true}}]);
});
test("Stage 1: Formatting tasks", () => {
  same([formatTask({ id: 3, text: 'Write report', priority: 'high', due: '2026-03-12', done: false }), formatTask({ id: 1, text: 'Plan', done: true })], ["[ ] 3 Write report (high, due 2026-03-12)", "[x] 1 Plan"]);
});
test("Stage 2: Adding with validation", () => {
  same((() => { const a = applyCommand([], ['add', 'Write report', '--priority', 'high']); return [a.output, a.tasks, applyCommand([], ['add']).output[0], applyCommand([], ['add', 'x', '--priority', 'urgent']).code, applyCommand([], ['add', 'x', '--due', 'friday']).output[0]]; })(), [["Added task 1: Write report"], [{"id": 1, "text": "Write report", "priority": "high", "done": false}], "Usage: add \"text\" [--priority low|normal|high] [--due YYYY-MM-DD]", 1, "Due dates look like 2026-03-12."]);
});
test("Stage 2: Listing sorts by priority", () => {
  same((() => { const t = [{ id: 1, text: 'A', priority: 'low', done: false }, { id: 2, text: 'B', priority: 'high', done: false }, { id: 3, text: 'C', priority: 'normal', done: true }]; return [applyCommand(t, ['list']).output, applyCommand(t, ['list', '--all']).output.length, applyCommand(t, ['list', '--priority', 'low']).output, applyCommand([], ['list']).output]; })(), [["[ ] 2 B (high)", "[ ] 1 A (low)"], 3, ["[ ] 1 A (low)"], ["No tasks."]]);
});
test("Stage 2: done, remove, stats and errors", () => {
  same((() => { const t = [{ id: 1, text: 'A', priority: 'low', done: false }, { id: 2, text: 'B', priority: 'high', done: false }]; const d = applyCommand(t, ['done', '2']); return [d.output[0], d.tasks[1].done, t[1].done, applyCommand(t, ['remove', '1']).tasks.length, applyCommand(d.tasks, ['stats']).output[0], applyCommand(t, ['done', '9']).output[0], applyCommand(t, ['fly']).code]; })(), ["Completed task 2", true, false, 1, "2 tasks: 1 open, 1 done", "No task with id 9", 1]);
});
test("Stage 3: runCli saves to tasks.json", async () => {
  same(await ((async () => { const fs = memoryFs(); const a = await runCli(['add', 'Ship it'], { fs }); const b = await runCli(['list'], { fs }); return [a, b.output, JSON.parse(fs.snapshot()['tasks.json'])[0].text]; })()), [{"output": ["Added task 1: Ship it"], "code": 0}, ["[ ] 1 Ship it (normal)"], "Ship it"]);
});
test("Stage 3: A broken file is reported and kept", async () => {
  same(await ((async () => { const fs = memoryFs({ 'tasks.json': '[{oops' }); const r = await runCli(['add', 'x'], { fs }); return [r, fs.snapshot()['tasks.json']]; })()), [{"output": ["tasks.json is not valid JSON. Fix or delete it."], "code": 1}, "[{oops"]);
});
