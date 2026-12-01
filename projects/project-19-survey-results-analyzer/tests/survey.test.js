// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/data.js")), require(path.join(__dirname, "../solution/survey.js")));
const { RESPONSES, STOPWORDS, averageOf, byTeam, featureRanking, nps, ratingCounts, topWords } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Average satisfaction and recommendation", () => {
  same([averageOf(RESPONSES, 'satisfaction'), averageOf(RESPONSES, 'recommend'), averageOf([], 'x')], [3.5, 7.4, 0]);
});
test("Stage 1: Rating counts", () => {
  same(ratingCounts(RESPONSES), [1, 1, 1, 3, 2]);
});
test("Stage 2: Feature ranking", () => {
  same(featureRanking(RESPONSES), [{"feature": "reports", "count": 5}, {"feature": "search", "count": 4}, {"feature": "export", "count": 2}]);
});
test("Stage 2: Net Promoter Score", () => {
  same(nps(RESPONSES), 13);
});
test("Stage 2: NPS extremes", () => {
  same([nps([{ recommend: 10 }]), nps([{ recommend: 6 }]), nps([{ recommend: 8 }]), nps([])], [100, -100, 0, 0]);
});
test("Stage 3: Top words", () => {
  same(topWords(RESPONSES, STOPWORDS, 4), [{"word": "reports", "count": 4}, {"word": "search", "count": 4}, {"word": "help", "count": 2}, {"word": "slow", "count": 2}]);
});
test("Stage 3: Words ignore punctuation and capitals", () => {
  same(topWords([{ comment: 'Slow! SLOW, slow?? ok' }], [], 2), [{"word": "slow", "count": 3}]);
});
test("Stage 3: Average per team", () => {
  same([byTeam(RESPONSES, 'satisfaction'), byTeam(RESPONSES, 'recommend')], [{"Sales": 4.7, "Support": 3, "Ops": 2.5}, {"Sales": 9.3, "Support": 6.7, "Ops": 5.5}]);
});
