// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/data.js")), require(path.join(__dirname, "../solution/engine.js")));
const { RULES, TRANSACTIONS, addRule, categorize, categorizeAll, monthlyTotals, topCategories, totalsByCategory, uncategorized } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Keyword rules ignore capitals", () => {
  same([categorize('FRESHMART GROCERY 112', RULES), categorize('Cafe Lumen', RULES), categorize('Bookshop on Elm', RULES)], ["Groceries", "Eating out", "Uncategorised"]);
});
test("Stage 1: The first matching rule wins", () => {
  same(categorize('grocery cafe', [{ keyword: 'cafe', category: 'A' }, { keyword: 'grocery', category: 'B' }]), "A");
});
test("Stage 1: categorizeAll adds categories without changing the originals", () => {
  same([categorizeAll(TRANSACTIONS, RULES).map((t) => t.category).slice(0, 3), 'category' in TRANSACTIONS[0]], [["Groceries", "Transport", "Eating out"], false]);
});
test("Stage 2: Totals by category", () => {
  same(totalsByCategory(categorizeAll(TRANSACTIONS, RULES)), {"Groceries": 105.5, "Transport": 98, "Eating out": 11.25, "Uncategorised": 35.99, "Bills": 71.45});
});
test("Stage 2: Monthly totals", () => {
  same(monthlyTotals(TRANSACTIONS), {"2026-09": 223.24, "2026-10": 98.95});
});
test("Stage 2: Top categories", () => {
  same(topCategories({ a: 5, b: 20, c: 12 }, 2), [{"category": "b", "total": 20}, {"category": "c", "total": 12}]);
});
test("Stage 3: Uncategorised transactions", () => {
  same(uncategorized(categorizeAll(TRANSACTIONS, RULES)).map((t) => t.id), [5, 8]);
});
test("Stage 3: Adding a rule returns a new array", () => {
  same((() => { const r = addRule(RULES, ' Streamly ', 'Subscriptions'); return [r.ok, r.rules.length, r.rules[4], RULES.length]; })(), [true, 5, {"keyword": "streamly", "category": "Subscriptions"}, 4]);
});
test("Stage 3: Empty and duplicate rules are refused", () => {
  same([addRule(RULES, '', 'X').error, addRule(RULES, 'CAFE', 'Coffee').error], ["Enter a keyword and a category.", "There is already a rule for cafe."]);
});
