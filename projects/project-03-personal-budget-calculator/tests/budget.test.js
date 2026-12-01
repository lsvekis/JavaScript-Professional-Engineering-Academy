// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/budget.js")));
const { budgetStatus, formatMoney, monthlyIncome, monthsToGoal, parseAmount, remaining, roundMoney, ruleAmount, savingsRate, totalExpenses } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: $18/hour for 20 hours a week is $1,560 a month", () => {
  same(monthlyIncome(18, 20), 1560);
});
test("Stage 1: Monthly income is rounded to cents", () => {
  same(monthlyIncome(15.5, 13), 873.17);
});
test("Stage 1: Expenses are added", () => {
  same(totalExpenses(700, 300, 100, 150), 1250);
});
test("Stage 1: Expenses with cents do not show floating-point noise", () => {
  same(totalExpenses(0.1, 0.2, 0, 0), 0.3);
});
test("Stage 1: Remaining can be negative", () => {
  same([remaining(1560, 1250), remaining(1000, 1200.5)], [310, -200.5]);
});
test("Stage 2: Status at the boundaries", () => {
  same([budgetStatus(1000, 1001), budgetStatus(1000, 901), budgetStatus(1000, 900), budgetStatus(1000, 0)], ["Over budget", "Tight", "Healthy", "Healthy"]);
});
test("Stage 2: 50/30/20 amounts", () => {
  same([ruleAmount(1560, 'needs'), ruleAmount(1560, 'wants'), ruleAmount(1560, 'savings')], [780, 468, 312]);
});
test("Stage 2: An unknown rule category is 0", () => {
  same(ruleAmount(1560, 'fun'), 0);
});
test("Stage 2: Savings rate to one decimal; 0 with no income", () => {
  same([savingsRate(1560, 310), savingsRate(0, 50)], [19.9, 0]);
});
test("Stage 3: Saving $310 a month reaches $1,000 in 4 months", () => {
  same(monthsToGoal(1000, 310), 4);
});
test("Stage 3: An exact multiple takes exactly that many months", () => {
  same(monthsToGoal(900, 300), 3);
});
test("Stage 3: Nothing saved means not reachable (no endless loop)", () => {
  same([monthsToGoal(500, 0), monthsToGoal(500, -20)], [-1, -1]);
});
test("Stage 3: A goal of 0 is already reached", () => {
  same(monthsToGoal(0, 100), 0);
});
test("Stage 3: Valid amounts become numbers", () => {
  same(parseAmount(' 12.50 '), {"ok": true, "value": 12.5});
});
test("Stage 3: Empty, text and negative amounts are rejected", () => {
  same([parseAmount('').error, parseAmount('ten').error, parseAmount('-5').error], ["Enter a number.", "Enter a number.", "Enter an amount of 0 or more."]);
});
test("Stage 3: Zero is allowed", () => {
  same(parseAmount('0').ok, true);
});
