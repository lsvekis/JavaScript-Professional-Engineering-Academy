// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/data.js")), require(path.join(__dirname, "../solution/subs.js")));
const { SUBSCRIPTIONS, byCategory, monthlyCost, mostExpensive, savings, totalMonthly, totalYearly, unused, validateSubscription } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Monthly cost for each cycle", () => {
  same(SUBSCRIPTIONS.map(monthlyCost), [12.99, 10.99, 8.33, 10.83, 4.99, 19]);
});
test("Stage 1: Totals", () => {
  same([totalMonthly(SUBSCRIPTIONS), totalYearly(SUBSCRIPTIONS)], [67.13, 805.56]);
});
test("Stage 1: No subscriptions cost nothing", () => {
  same([totalMonthly([]), totalYearly([])], [0, 0]);
});
test("Stage 2: Per category", () => {
  same(byCategory(SUBSCRIPTIONS), {"entertainment": 23.98, "productivity": 27.33, "news": 10.83, "health": 4.99});
});
test("Stage 2: Most expensive three", () => {
  same(mostExpensive(SUBSCRIPTIONS, 3), ["CodeLab", "Streamly", "TuneBox"]);
});
test("Stage 2: Ranking does not reorder the data", () => {
  same((mostExpensive(SUBSCRIPTIONS, 6), SUBSCRIPTIONS[0].name), "Streamly");
});
test("Stage 3: Unused for more than 30 days", () => {
  same([unused(SUBSCRIPTIONS, 30), unused(SUBSCRIPTIONS, 75)], [["TuneBox", "NewsDaily", "FitTrack"], ["FitTrack"]]);
});
test("Stage 3: Savings from a Set of names", () => {
  same(savings(SUBSCRIPTIONS, new Set(['TuneBox', 'NewsDaily', 'FitTrack'])), {"monthly": 26.81, "yearly": 321.72});
});
test("Stage 3: Nothing cancelled saves nothing", () => {
  same(savings(SUBSCRIPTIONS, new Set()), {"monthly": 0, "yearly": 0});
});
test("Stage 3: Validation", () => {
  same([validateSubscription({ name: 'Gym', price: '30', cycle: 'monthly' }, SUBSCRIPTIONS), validateSubscription({ name: 'streamly', price: '0', cycle: 'daily' }, SUBSCRIPTIONS)], [{}, {"name": "You already have streamly.", "price": "Enter a price above 0.", "cycle": "Choose weekly, monthly or yearly."}]);
});
