// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/finance.js")));
const { compoundBalance, formatMoney, monthlyPayment, monthsToPayOff, monthsToSave, parseNumber, roundMoney, scheduleText, simpleInterest, totalInterest } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Simple interest", () => {
  same(simpleInterest(5000, 4, 10), 2000);
});
test("Stage 1: Compound interest, monthly", () => {
  same(compoundBalance(5000, 4, 10, 12), 7454.16);
});
test("Stage 1: Compound interest, yearly", () => {
  same(compoundBalance(1000, 10, 2, 1), 1210);
});
test("Stage 1: Zero years leaves the principal", () => {
  same(compoundBalance(1000, 5, 0, 12), 1000);
});
test("Stage 2: Monthly payment", () => {
  same(monthlyPayment(20000, 6, 60), 386.66);
});
test("Stage 2: A 0% loan divides evenly", () => {
  same(monthlyPayment(1200, 0, 12), 100);
});
test("Stage 2: Total interest", () => {
  same(totalInterest(386.66, 60, 20000), 3199.6);
});
test("Stage 3: Months to pay off a card balance", () => {
  same(monthsToPayOff(3000, 19.99, 150), 25);
});
test("Stage 3: A payment that does not cover the interest never finishes", () => {
  same([monthsToPayOff(3000, 19.99, 40), monthsToPayOff(3000, 19.99, 0)], [-1, -1]);
});
test("Stage 3: A 0% balance", () => {
  same(monthsToPayOff(1000, 0, 250), 4);
});
test("Stage 3: Months to save with interest", () => {
  same([monthsToSave(1000, 250, 0), monthsToSave(1000, 0, 5), monthsToSave(6000, 500, 6)], [4, -1, 12]);
});
test("Stage 4: Valid numbers", () => {
  same(parseNumber('19.99', 100), {"ok": true, "value": 19.99});
});
test("Stage 4: Invalid numbers", () => {
  same([parseNumber('', 100).error, parseNumber('abc', 100).error, parseNumber('-1', 100).error, parseNumber('101', 100).error], ["Enter a number.", "Enter a number.", "Enter 0 or more.", "Enter 100 or less."]);
});
test("Stage 4: Schedule, first two months", () => {
  same(scheduleText(20000, 6, 60, 2), "Month 1: interest $100.00, principal $286.66, balance $19,713.34\nMonth 2: interest $98.57, principal $288.09, balance $19,425.25");
});
test("Stage 4: The schedule never has more rows than months", () => {
  same(scheduleText(1200, 0, 2, 5).split('\n').length, 2);
});
