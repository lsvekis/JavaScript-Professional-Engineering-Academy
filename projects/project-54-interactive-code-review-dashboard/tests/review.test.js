// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/review.js")));
const { DIFF, POINTS, RULES, SEVERITY_ORDER, createRule, decide, diffStats, dismiss, openFindings, parseDiff, reviewDiff, reviewMarkdown, riskScore } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Parsing the diff", () => {
  same((() => { const f = parseDiff(DIFF); return [f.map((x) => x.file + ' +' + x.added.length + ' -' + x.removed), f[0].added.map((a) => a.line), f[1].added[0]]; })(), [["src/cart.js +8 -1", "src/api.js +3 -1", "src/view.js +3 -1"], [11, 12, 14, 15, 16, 17, 18, 19], {"line": 2, "text": "const API_KEY = \"demo-123-not-real\";"}]);
});
test("Stage 1: Totals", () => {
  same([diffStats(parseDiff(DIFF)), diffStats(parseDiff('')), parseDiff('+++ b/a.js\n@@ -0,0 +1,2 @@\n+one\n+two')[0].added], [{"files": 3, "added": 14, "removed": 3}, {"files": 0, "added": 0, "removed": 0}, [{"line": 1, "text": "one"}, {"line": 2, "text": "two"}]]);
});
test("Stage 2: The rule factory", () => {
  same((() => { const r = createRule('x', 'info', /foo/, 'Found foo.'); return [r.id, r.severity, r.message, r.check('a foo b'), r.check('bar'), RULES.find((x) => x.id === 'loose-equality').check('if (a === b)'), RULES.find((x) => x.id === 'loose-equality').check('if (a == b)')]; })(), ["x", "info", "Found foo.", true, false, false, true]);
});
test("Stage 2: Findings in order", () => {
  same(reviewDiff(parseDiff(DIFF), RULES).map((f) => f.id), ["src/api.js:2:secret", "src/view.js:20:inner-html", "src/view.js:22:inner-html", "src/cart.js:11:console-log", "src/cart.js:16:loose-equality", "src/cart.js:17:todo"]);
});
test("Stage 2: Risk", () => {
  same((() => { const files = parseDiff(DIFF); const f = reviewDiff(files, RULES); return [riskScore(f, diffStats(files)), riskScore(f.filter((x) => x.severity !== 'error'), diffStats(files)), riskScore([], { added: 120 }), riskScore(Array(12).fill({ severity: 'error' }), { added: 0 })]; })(), [{"score": 37, "level": "high"}, {"score": 7, "level": "low"}, {"score": 2, "level": "low"}, {"score": 100, "level": "high"}]);
});
test("Stage 3: Dismissals need a reason", () => {
  same((() => { const d0 = {}; let err = ''; try { dismiss(d0, 'a', ' ok '); } catch (e) { err = e.message; } const d1 = dismiss(d0, 'a', ' Test fixture only '); return [err, d1, d0]; })(), ["Explain why this finding can be dismissed (5+ characters).", {"a": "Test fixture only"}, {}]);
});
test("Stage 3: Decisions", () => {
  same((() => { const f = reviewDiff(parseDiff(DIFF), RULES); const noErrors = f.filter((x) => x.severity !== 'error'); const notes = f.filter((x) => x.severity === 'info'); return [decide(f), decide(noErrors), decide(notes), decide([]), openFindings(f, { [f[0].id]: 'reason' }).length]; })(), [{"decision": "Request changes", "reason": "3 errors must be fixed."}, {"decision": "Comment", "reason": "2 warnings to consider."}, {"decision": "Approve", "reason": "1 note."}, {"decision": "Approve", "reason": "No open findings."}, 5]);
});
test("Stage 3: Markdown", () => {
  same((() => { const f = reviewDiff(parseDiff(DIFF), RULES).filter((x) => x.severity === 'warning'); return [reviewMarkdown(f, decide(f)), reviewMarkdown([], decide([]))]; })(), ["## Review: Comment\n\n2 warnings to consider.\n\n- **src/cart.js:11** (warning) Remove debugging output.\n- **src/cart.js:16** (warning) Use === instead of ==.", "## Review: Approve\n\nNo open findings."]);
});
