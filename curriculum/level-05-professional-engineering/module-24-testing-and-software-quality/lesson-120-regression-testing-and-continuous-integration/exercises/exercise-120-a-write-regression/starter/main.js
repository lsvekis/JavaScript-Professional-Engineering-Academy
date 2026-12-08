const { assert } = academy;
const t = academy.tests();
// Bug #88: "A name with an apostrophe becomes two words in the greeting" e.g. O'Neil -> "Hello, O' Neil"
function greet(name) { return "Hello, " + name.split(/[^a-zA-Z]+/).join(" ") + "!"; }
t.test("greets a simple name", () => assert.equal(greet("Ada"), "Hello, Ada!"));
t.run();
