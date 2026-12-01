// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/password.js")));
const { COMMON, advice, assess, hasDigit, hasLower, hasSymbol, hasUpper, isCommon, scorePassword, strengthLabel } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Lower-case letters", () => {
  same([hasLower('abc'), hasLower('ABC1')], [true, false]);
});
test("Stage 1: Capitals", () => {
  same([hasUpper('abC'), hasUpper('abc')], [true, false]);
});
test("Stage 1: Digits", () => {
  same([hasDigit('a1'), hasDigit('abc')], [true, false]);
});
test("Stage 1: Symbols, but not spaces", () => {
  same([hasSymbol('a-b'), hasSymbol('a b'), hasSymbol('Ab1')], [true, false, false]);
});
test("Stage 1: An empty password has nothing", () => {
  same([hasLower(''), hasUpper(''), hasDigit(''), hasSymbol('')], [false, false, false, false]);
});
test("Stage 2: Scores", () => {
  same([scorePassword('sunflower'), scorePassword('Sunflower42'), scorePassword('Sunflower-42-Garden'), scorePassword('')], [2, 4, 6, 0]);
});
test("Stage 2: Length boundaries", () => {
  same([scorePassword('abcdefg'), scorePassword('abcdefgh'), scorePassword('abcdefghijk'), scorePassword('abcdefghijkl')], [1, 2, 2, 3]);
});
test("Stage 2: Labels", () => {
  same([0, 2, 3, 4, 5, 6].map(strengthLabel), ["Weak", "Weak", "Fair", "Fair", "Strong", "Very strong"]);
});
test("Stage 3: Common passwords match whole entries, ignoring capitals", () => {
  same([isCommon('password'), isCommon('PassWord'), isCommon('Password1'), isCommon('pass'), isCommon('')], [true, true, false, false, false]);
});
test("Stage 3: Advice lists what is missing", () => {
  same(advice('sunflower'), "Use at least 12 characters. Add a capital letter. Add a digit. Add a symbol such as - or !.");
});
test("Stage 3: Advice for a strong password", () => {
  same(advice('Sunflower-42-Garden'), "Looks good.");
});
test("Stage 3: assess puts it together; common passwords score 0", () => {
  same([assess('qwerty').score, assess('qwerty').label, assess('Sunflower-42-Garden').label], [0, "Weak", "Very strong"]);
});
