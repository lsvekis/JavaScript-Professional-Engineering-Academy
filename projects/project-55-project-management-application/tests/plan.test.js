// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/plan.js")));
const { PLAN, START, addDays, analyzeSchedule, findCycle, progress, schedule, statusOf, toggleDone, topoSort, validateNewTask } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Dependency order", () => {
  same([topoSort(PLAN), topoSort([{ id: 'b', deps: ['a'] }, { id: 'a', deps: [] }])], [["brief", "design", "content", "build", "review", "launch"], ["a", "b"]]);
});
test("Stage 1: Cycles and unknown tasks", () => {
  same((() => { const msg = (t) => { try { topoSort(t); return 'ok'; } catch (e) { return e.message; } }; const loop = [{ id: 'a', deps: ['c'] }, { id: 'b', deps: ['a'] }, { id: 'c', deps: ['b'] }]; return [findCycle(PLAN), findCycle(loop), msg(loop), msg([{ id: 'a', deps: ['a'] }]), msg([{ id: 'a', deps: ['zz'] }])]; })(), [null, ["a", "c", "b", "a"], "Dependency cycle: a → c → b → a", "Dependency cycle: a → a", "Task \"a\" depends on unknown task \"zz\"."]);
});
test("Stage 2: Schedule", () => {
  same(schedule(PLAN, START).map((r) => r.id + ' ' + r.start + '-' + r.end + ' ' + r.startDate + '..' + r.endDate), ["brief 0-2 2026-03-02..2026-03-03", "design 2-6 2026-03-04..2026-03-07", "content 2-5 2026-03-04..2026-03-06", "build 6-11 2026-03-08..2026-03-12", "review 11-13 2026-03-13..2026-03-14", "launch 13-14 2026-03-15..2026-03-15"]);
});
test("Stage 2: Slack and the critical path", () => {
  same([analyzeSchedule(PLAN), analyzeSchedule(PLAN.map((t) => (t.id === 'content' ? { ...t, days: 10 } : t))).critical], [{"finish": 14, "slack": {"brief": 0, "design": 0, "content": 6, "build": 0, "review": 0, "launch": 0}, "critical": ["brief", "design", "build", "review", "launch"]}, ["brief", "content", "review", "launch"]]);
});
test("Stage 3: Status and progress", () => {
  same((() => { const t = toggleDone(PLAN, 'brief'); return [PLAN.map((x) => statusOf(PLAN, x.id)), t.map((x) => statusOf(t, x.id)), progress(t), progress(PLAN), PLAN[0].done]; })(), [["ready", "blocked", "blocked", "blocked", "blocked", "blocked"], ["done", "ready", "ready", "blocked", "blocked", "blocked"], {"done": 1, "total": 6, "percent": 12}, {"done": 0, "total": 6, "percent": 0}, false]);
});
test("Stage 3: Order is enforced", () => {
  same((() => { const msg = (f) => { try { f(); return 'ok'; } catch (e) { return e.message; } }; const t = toggleDone(toggleDone(PLAN, 'brief'), 'design'); return [msg(() => toggleDone(PLAN, 'launch')), msg(() => toggleDone(t, 'brief')), toggleDone(t, 'design').find((x) => x.id === 'design').done]; })(), ["Finish Accessibility review first.", "Reopen Design the pages first.", false]);
});
test("Stage 3: New task validation", () => {
  same([validateNewTask(PLAN, { title: '', days: 0, deps: ['nope'] }), validateNewTask(PLAN, { title: 'launch', days: 2.5, deps: [] }), validateNewTask(PLAN, { title: 'Announce', days: 1, deps: ['launch'] })], [["Give the task a title.", "Days must be a whole number from 1 to 60.", "Unknown dependency \"nope\"."], ["A task called \"launch\" already exists.", "Days must be a whole number from 1 to 60."], []]);
});
