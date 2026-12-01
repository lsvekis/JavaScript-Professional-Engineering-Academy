// Run with: node --test   (Node 18+, no dependencies)
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const tip = require(path.join(__dirname, "../solution/tip.js"));

test("tip, total and split for the default values", () => {
  assert.equal(tip.calculateTip(80, 15), 12);
  assert.equal(tip.totalWithTip(80, 15), 92);
  assert.equal(tip.splitAmount(92, 2), 46);
});
test("split rounds up to cover the bill", () => {
  assert.equal(tip.splitAmount(100, 3), 33.34);
  assert.equal(tip.splitAmount(89.1, 1), 89.1);
});
test("validation boundaries", () => {
  assert.equal(tip.validateInputs("80", "100", "50").ok, true);
  assert.equal(tip.validateInputs("80", "100.5", "2").ok, false);
  assert.equal(tip.validateInputs("80", "15", "51").ok, false);
  assert.equal(tip.validateInputs("0", "15", "2").ok, false);
});
