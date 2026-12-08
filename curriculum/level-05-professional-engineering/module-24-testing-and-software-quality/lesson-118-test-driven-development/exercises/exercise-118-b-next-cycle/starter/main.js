const { assert } = academy;
const t = academy.tests();
// Existing behaviour: plural(1, "cat") -> "1 cat", plural(2, "cat") -> "2 cats".
// New tests (red): zero uses the plural, "y" after a consonant becomes "ies", and an irregular map is supported.
function plural(n, word, irregular = {}) {
  return n + " " + (n === 1 ? word : word + "s");
}
t.test("one cat", () => assert.equal(plural(1, "cat"), "1 cat"));
t.test("two cats", () => assert.equal(plural(2, "cat"), "2 cats"));
t.test("zero cats", () => assert.equal(plural(0, "cat"), "0 cats"));
t.test("three cities", () => assert.equal(plural(3, "city"), "3 cities"));
t.test("two days", () => assert.equal(plural(2, "day"), "2 days"));
t.test("irregular", () => assert.equal(plural(4, "mouse", { mouse: "mice" }), "4 mice"));
t.run();
