const { assert } = academy;
const t = academy.tests();
function greet(name) { return "Hello, " + name.trim().split(/\s+/).join(" ") + "!"; }
t.test("greets a simple name", () => assert.equal(greet("Ada"), "Hello, Ada!"));
t.test("regression #88: keeps apostrophes", () => assert.equal(greet("O'Neil"), "Hello, O'Neil!"));
t.run();
