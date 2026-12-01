// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/tracker.js")));
const { BUDGETS, SAMPLE_EXPENSES, budgetWarnings, categoryBars, totalOf, validateExpense } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Total", () => {
  same([totalOf(SAMPLE_EXPENSES), totalOf([])], [187.5, 0]);
});
test("Stage 1: Category bars", () => {
  same(categoryBars(SAMPLE_EXPENSES, BUDGETS).map((b) => [b.category, b.total, b.percent, b.over]), [["Groceries", 112.5, 100, false], ["Transport", 45, 40, false], ["Fun", 0, 0, false], ["Bills", 30, 27, false]]);
});
test("Stage 2: A valid expense", () => {
  same(validateExpense({ description: 'Coffee', amount: '3.5', category: 'Fun', date: '2026-11-30' }, BUDGETS), {});
});
test("Stage 2: Every problem is reported", () => {
  same(validateExpense({ description: ' ', amount: '0', category: 'Pets', date: '' }, BUDGETS), {"description": "Enter a description.", "amount": "Enter an amount above 0.", "category": "Choose a category.", "date": "Choose a date."});
});
test("Stage 3: Budget warnings", () => {
  same(budgetWarnings(categoryBars([...SAMPLE_EXPENSES, { id: 9, date: '2026-11-30', description: 'Concert', amount: 50, category: 'Fun' }], BUDGETS)), ["Fun is $10.00 over its $40 budget."]);
});
