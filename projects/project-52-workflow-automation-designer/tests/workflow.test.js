// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/workflow.js")));
const { ACTIONS, ACTION_WORDS, DEFAULT_RULES, FIELDS, OPERATORS, OP_WORDS, TICKETS, applyActions, describeRule, exportRules, importRules, makeActions, makeOperators, matches, moveRule, runWorkflow, summarize, validateRule } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Operator strategies", () => {
  same((() => { const o = makeOperators(); return [o.equals('High', 'high'), o.notEquals('a', 'A'), o.contains('Refund request', 'REFUND'), o.gt(120, '100'), o.lt('45', '10'), o.equals('', '')]; })(), [true, false, true, true, false, true]);
});
test("Stage 1: Action strategies never change the original", () => {
  same((() => { const a = makeActions(); const t = TICKETS[0]; const r = a.tag(a.tag(a.assign(t, 'Billing'), 'money'), 'money'); return [r.assignee, r.tags, t.tags, t.assignee, a.priority(t, 'low').priority]; })(), ["Billing", ["money"], [], "", "low"]);
});
test("Stage 1: Matching all and any", () => {
  same([TICKETS.filter((t) => matches(DEFAULT_RULES[0], t)).map((t) => t.id), TICKETS.filter((t) => matches(DEFAULT_RULES[1], t)).map((t) => t.id), matches({ match: 'all', conditions: [{ field: 'channel', op: 'equals', value: 'chat' }, { field: 'amount', op: 'gt', value: '10' }] }, TICKETS[4])], [["T-101", "T-103", "T-105"], ["T-101", "T-103"], true]);
});
test("Stage 1: Applying and describing", () => {
  same([applyActions(TICKETS[3], DEFAULT_RULES[2].actions).assignee, describeRule(DEFAULT_RULES[0]), describeRule(DEFAULT_RULES[2])], ["On-call", "When subject contains \"refund\" or subject contains \"invoice\" → assign Billing, tag money", "When subject contains \"down\" → set priority urgent, assign On-call (then stop)"]);
});
test("Stage 2: Validation messages", () => {
  same([validateRule({ name: ' ', conditions: [], actions: [] }), validateRule({ name: 'x', conditions: [{ field: 'colour', op: 'like', value: 'a' }, { field: 'amount', op: 'gt', value: 'lots' }], actions: [{ type: 'email', value: 'a' }, { type: 'tag', value: '' }] }), validateRule(DEFAULT_RULES[3])], [["Give the rule a name.", "Add at least one condition.", "Add at least one action."], ["Condition 1: unknown field \"colour\".", "Condition 1: unknown operator \"like\".", "Condition 2: gt needs a number.", "Action 1: unknown action \"email\".", "Action 2: needs a value."], []]);
});
test("Stage 2: Running the workflow", () => {
  same((() => { const r = runWorkflow(DEFAULT_RULES, TICKETS); return [r.records.map((t) => t.assignee + '/' + t.tags.join('+')), r.counts, r.stopped, r.log.length, summarize(r), TICKETS[0].assignee]; })(), [["Billing/money+review", "Support/", "Billing/money+review", "On-call/", "Billing/money"], {"r1": 3, "r2": 2, "r3": 1, "r4": 1}, 1, 7, "5 tickets · 7 rule matches · 1 stopped early", ""]);
});
test("Stage 2: Rule order matters", () => {
  same(runWorkflow([DEFAULT_RULES[3], DEFAULT_RULES[0]], [TICKETS[0]]).records[0].assignee, "Billing");
});
test("Stage 3: Moving rules", () => {
  same([moveRule(DEFAULT_RULES, 'r2', -1).map((r) => r.id), moveRule(DEFAULT_RULES, 'r1', -1).map((r) => r.id), moveRule(DEFAULT_RULES, 'r4', 1).map((r) => r.id), DEFAULT_RULES[0].id], [["r2", "r1", "r3", "r4"], ["r1", "r2", "r3", "r4"], ["r1", "r2", "r3", "r4"], "r1"]);
});
test("Stage 3: Import and export", () => {
  same((() => { const back = importRules(exportRules(DEFAULT_RULES)); const mixed = importRules(JSON.stringify({ version: 1, rules: [DEFAULT_RULES[1], { name: 'Bad', conditions: [], actions: [{ type: 'tag', value: 'x' }] }] })); return [back.rules.length, back.errors, importRules('hello').errors, importRules('{"rules": []}').errors, mixed.rules.map((r) => r.id), mixed.errors]; })(), [4, [], ["The file is not valid JSON."], ["Not a workflow file."], ["r2"], ["Rule 2 (Bad): Add at least one condition."]]);
});
