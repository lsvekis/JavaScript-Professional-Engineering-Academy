// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/lms.js")));
const { COURSES, PASS_MARK, certificate, completeLesson, courseProgress, createBus, createLms, emptyState, gradeQuiz, isComplete, nextLesson, overview } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: The event bus", () => {
  same((() => { const bus = createBus(); const seen = []; const off = bus.on('x', (p) => seen.push('a' + p)); bus.on('x', (p) => seen.push('b' + p)); bus.emit('x', 1); off(); bus.emit('x', 2); bus.emit('none', 3); return seen; })(), ["a1", "b1", "b2"]);
});
test("Stage 1: Completing lessons", () => {
  same((() => { const s = { enrolled: ['js-basics'], done: {}, quiz: {} }; const a = completeLesson(s, 'js-basics', 'vars'); let err = ''; try { completeLesson(s, 'web-a11y', 'labels'); } catch (e) { err = e.message; } return [a.done, completeLesson(a, 'js-basics', 'vars') === a, s.done, err]; })(), [{"js-basics": ["vars"]}, true, {}, "Enroll in the course first."]);
});
test("Stage 1: Progress", () => {
  same([courseProgress(COURSES[0], { done: { 'js-basics': ['vars'] } }), courseProgress(COURSES[1], { done: {} })], [{"done": 1, "total": 3, "percent": 33, "minutesLeft": 35}, {"done": 0, "total": 2, "percent": 0, "minutesLeft": 30}]);
});
test("Stage 2: Grading", () => {
  same([gradeQuiz(COURSES[0].quiz, { q1: 1, q2: 0 }), gradeQuiz(COURSES[1].quiz, { q1: 0, q2: 1 }).passed], [{"correct": 1, "total": 3, "percent": 33, "passed": false, "wrong": ["q2", "q3"]}, true]);
});
test("Stage 2: The service emits events, and course:completed once", () => {
  same((() => { const bus = createBus(); const events = []; for (const n of ['enrolled', 'lesson:completed', 'quiz:graded', 'course:completed']) bus.on(n, (e) => events.push(n + ':' + (e.percent ?? e.title))); const lms = createLms({ courses: COURSES, bus }); lms.enroll('web-a11y'); lms.complete('web-a11y', 'labels'); lms.submitQuiz('web-a11y', { q1: 0, q2: 1 }); lms.complete('web-a11y', 'focus'); lms.complete('web-a11y', 'focus'); lms.submitQuiz('web-a11y', { q1: 0, q2: 1 }); return [events, lms.enroll('web-a11y'), lms.state.quiz]; })(), [["enrolled:Accessible Interfaces", "lesson:completed:50", "quiz:graded:100", "lesson:completed:100", "course:completed:Accessible Interfaces", "quiz:graded:100"], false, {"web-a11y": 100}]);
});
test("Stage 3: Next lesson and certificate", () => {
  same([nextLesson(COURSES[0], { done: { 'js-basics': ['vars'] } }).title, nextLesson(COURSES[1], { done: { 'web-a11y': ['labels', 'focus'] } }), certificate('Dana Lee', COURSES[0], '2026-03-10')], ["Functions", null, "Certificate of completion: Dana Lee completed JavaScript Basics on 10 March 2026."]);
});
test("Stage 3: Overview", () => {
  same([overview(COURSES, { enrolled: ['js-basics', 'web-a11y'], done: { 'web-a11y': ['labels', 'focus'] }, quiz: { 'web-a11y': 100 } }), overview(COURSES, emptyState())], ["2 enrolled · 1 completed · 45 min left", "0 enrolled · 0 completed · 0 min left"]);
});
