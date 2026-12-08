const { assert } = academy;
const t = academy.tests();
function initials(name) { return name.split(" ").map((p) => p[0].toUpperCase()).join(""); }
t.test("two names", () => assert.equal(initials("ada lovelace"), "AL"));
t.test("extra spaces", () => assert.equal(initials("  grace   hopper "), "GH"));
t.test("single name", () => assert.equal(initials("Prince"), "P"));
t.run();
