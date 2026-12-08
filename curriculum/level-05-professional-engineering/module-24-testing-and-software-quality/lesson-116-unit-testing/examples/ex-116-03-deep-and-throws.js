const { assert } = academy;
const t = academy.tests();
function parseTags(text) {
  if (typeof text !== "string") throw new TypeError("tags must be a string");
  return [...new Set(text.split(",").map((s) => s.trim().toLowerCase()).filter(Boolean))];
}
t.test("splits, trims and lower-cases", () => assert.deepEqual(parseTags("JS, Web ,  js,"), ["js", "web"]));
t.test("equal is not enough for arrays", () => assert.throws(() => assert.equal(parseTags("a"), ["a"]), academy.assert.AssertionError));
t.test("rejects non-strings", () => assert.throws(() => parseTags(null), { name: "TypeError", message: /string/ }));
t.run();
