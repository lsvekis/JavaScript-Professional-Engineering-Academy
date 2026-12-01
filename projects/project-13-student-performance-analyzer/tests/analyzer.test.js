// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/data.js")), require(path.join(__dirname, "../solution/analyzer.js")));
const { STUDENTS, average, gradeDistribution, letterFor, needsSupport, rankStudents, studentSummaries, subjectAverages, weakestSubject } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Averages to one decimal", () => {
  same([average([90, 80, 75]), average([1, 2]), average([])], [81.7, 1.5, 0]);
});
test("Stage 1: Letters", () => {
  same([95, 90, 89.9, 70, 60, 59].map(letterFor), ["A", "A", "B", "C", "D", "F"]);
});
test("Stage 1: Student summaries", () => {
  same(studentSummaries(STUDENTS).slice(0, 2), [{"name": "Ana", "average": 86.3, "letter": "B"}, {"name": "Bilal", "average": 73.3, "letter": "C"}]);
});
test("Stage 2: Ranking", () => {
  same(rankStudents(studentSummaries(STUDENTS)).map((s) => s.name), ["Femi", "Chen", "Ana", "Eli", "Bilal", "Dara"]);
});
test("Stage 2: Top two", () => {
  same(rankStudents(studentSummaries(STUDENTS), 2), [{"name": "Femi", "average": 94.3, "letter": "A"}, {"name": "Chen", "average": 90, "letter": "A"}]);
});
test("Stage 2: Distribution", () => {
  same(gradeDistribution(studentSummaries(STUDENTS)), {"A": 2, "B": 1, "C": 2, "D": 0, "F": 1});
});
test("Stage 2: Ranking does not reorder the original", () => {
  same((() => { const s = studentSummaries(STUDENTS); rankStudents(s); return s[0].name; })(), "Ana");
});
test("Stage 3: Subject averages", () => {
  same(subjectAverages(STUDENTS), {"math": 79, "science": 79.5, "english": 81.7});
});
test("Stage 3: Weakest subject", () => {
  same([weakestSubject({ math: 54, science: 61, english: 58 }), weakestSubject({ a: 5 })], ["math", "a"]);
});
test("Stage 3: Support list", () => {
  same(needsSupport(STUDENTS, 70), [{"name": "Dara", "average": 57.7, "weakest": "math"}]);
});
test("Stage 3: A higher threshold adds students", () => {
  same(needsSupport(STUDENTS, 80).map((s) => s.name), ["Bilal", "Dara", "Eli"]);
});
test("Stage 3: No students", () => {
  same([subjectAverages([]), needsSupport([], 50)], [{}, []]);
});
